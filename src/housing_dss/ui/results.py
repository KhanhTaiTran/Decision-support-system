"""Result tables, Top-3 highlight cards, CSV export, and visual analytics."""

import csv
import io
from typing import Any

import altair as alt
import pandas as pd
import streamlit as st

from housing_dss.criteria import CRITERIA


def format_rooms(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Map ranking records to the English column labels shown in the app."""
    labels = {key: value[0] for key, value in CRITERIA.items()}
    include_address = any(room.get("address") for room in rows)
    formatted = []
    for room in rows:
        item: dict[str, Any] = {
            "ID": room["id"],
            "Room": room["name"],
        }
        if include_address:
            item["Address"] = room.get("address", "")
        item.update({labels[key]: room[key] for key in CRITERIA})
        item["TOPSIS score"] = round(room["score"], 4)
        formatted.append(item)
    return formatted


def rooms_to_csv(ranked: list[dict[str, Any]]) -> str:
    """Serialize ranked rooms and TOPSIS calculation metrics to a UTF-8 CSV string."""
    labels = {key: value[0] for key, value in CRITERIA.items()}
    include_address = any(room.get("address") for room in ranked)
    fieldnames = [
        "Rank",
        "ID",
        "Room",
        *(["Address"] if include_address else []),
        *[labels[key] for key in CRITERIA],
        "D+",
        "D-",
        "TOPSIS score",
        "Source",
    ]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames)
    writer.writeheader()
    for rank, room in enumerate(ranked, start=1):
        row = {
            "Rank": rank,
            "ID": room["id"],
            "Room": room["name"],
            **{labels[key]: room[key] for key in CRITERIA},
            "D+": round(room["d_plus"], 6),
            "D-": round(room["d_minus"], 6),
            "TOPSIS score": round(room["score"], 6),
            "Source": room.get("source", ""),
        }
        if include_address:
            row["Address"] = room.get("address", "")
        writer.writerow(row)
    return buffer.getvalue()


def _top_card_badges(top_rooms: list[dict[str, Any]]) -> dict[str, list[str]]:
    """Compute concise advantage badges for each room in the Top-3 shortlist."""
    badges: dict[str, list[str]] = {room["id"]: [] for room in top_rooms}
    if not top_rooms:
        return badges
    badges[top_rooms[0]["id"]].append("Top Match")
    if len(top_rooms) == 1:
        return badges

    min_cost = min(room["monthly_cost_vnd"] for room in top_rooms)
    min_dist = min(room["distance_km"] for room in top_rooms)
    max_area = max(room["area_m2"] for room in top_rooms)
    for room in top_rooms:
        if room["monthly_cost_vnd"] == min_cost:
            badges[room["id"]].append("Lowest Cost")
        if room["distance_km"] == min_dist:
            badges[room["id"]].append("Closest")
        if room["area_m2"] == max_area:
            badges[room["id"]].append("Largest Area")
    return badges


def _render_top_cards(top_rooms: list[dict[str, Any]]) -> None:
    """Render visual highlight cards for the top-ranked rooms."""
    badges_by_id = _top_card_badges(top_rooms)
    cols = st.columns(len(top_rooms))
    for rank, (col, room) in enumerate(zip(cols, top_rooms), start=1):
        with col:
            with st.container(border=True):
                badge_text = " · ".join(badges_by_id[room["id"]])
                st.caption(f"Rank #{rank} · {badge_text}")
                st.markdown(f"**{room['id']} — {room['name']}**")
                st.metric("TOPSIS Score", f"{room['score']:.4f}")
                address_line = f"- **Address:** {room['address']}\n" if room.get("address") else ""
                st.write(
                    f"{address_line}"
                    f"- **Cost:** {int(room['monthly_cost_vnd']):,} VND/mo\n"
                    f"- **Distance:** {room['distance_km']:.1f} km\n"
                    f"- **Area:** {room['area_m2']:.0f} m²\n"
                    f"- **Security / Amenities:** {int(room['security_score'])}/5 · {int(room['amenities_score'])}/5"
                )


def build_normalized_top3_df(ranked: list[dict[str, Any]]) -> pd.DataFrame:
    """Normalize Top-3 criterion values to [0, 1] (higher = better) within eligible rooms."""
    short_labels = {
        "monthly_cost_vnd": "Low Cost",
        "distance_km": "Near Campus",
        "area_m2": "Floor Area",
        "security_score": "Security",
        "amenities_score": "Amenities",
    }
    rows: list[dict[str, Any]] = []
    top_rooms = ranked[:3]
    for key, (_, is_benefit) in CRITERIA.items():
        values = [float(room[key]) for room in ranked]
        low, high = min(values), max(values)
        span = high - low
        for rank, room in enumerate(top_rooms, start=1):
            val = float(room[key])
            if span == 0:
                norm = 1.0
            elif is_benefit:
                norm = (val - low) / span
            else:
                norm = (high - val) / span
            rows.append(
                {
                    "Room": f"#{rank} {room['id']} ({room['name']})",
                    "Criterion": short_labels[key],
                    "Normalized Score": round(norm, 3),
                }
            )
    return pd.DataFrame(rows)


def _render_visual_analytics(ranked: list[dict[str, Any]]) -> None:
    """Render offline Altair charts comparing TOPSIS scores and Top-3 criterion profiles."""
    tab_scores, tab_profile = st.tabs(["TOPSIS Score Ranking", "Top-3 Criterion Comparison"])

    with tab_scores:
        score_df = pd.DataFrame(
            [
                {
                    "Label": f"{room['id']} - {room['name']}",
                    "TOPSIS Score": round(room["score"], 4),
                    "Tier": "Top 3" if idx < 3 else "Other Eligible",
                }
                for idx, room in enumerate(ranked)
            ]
        )
        chart = (
            alt.Chart(score_df)
            .mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4)
            .encode(
                x=alt.X("TOPSIS Score:Q", scale=alt.Scale(domain=[0, 1])),
                y=alt.Y("Label:N", sort="-x", title=None),
                color=alt.Color(
                    "Tier:N",
                    scale=alt.Scale(domain=["Top 3", "Other Eligible"], range=["#2563eb", "#94a3b8"]),
                    legend=alt.Legend(title=None, orient="top"),
                ),
                tooltip=["Label", "TOPSIS Score", "Tier"],
            )
            .properties(height=max(200, min(460, 26 * len(ranked))))
        )
        st.altair_chart(chart, width="stretch")

    with tab_profile:
        norm_df = build_normalized_top3_df(ranked)
        profile_chart = (
            alt.Chart(norm_df)
            .mark_bar()
            .encode(
                x=alt.X("Criterion:N", title=None, axis=alt.Axis(labelAngle=0)),
                y=alt.Y("Normalized Score:Q", scale=alt.Scale(domain=[0, 1]), title="Relative Performance (0–1)"),
                color=alt.Color("Room:N", legend=alt.Legend(title=None, orient="top")),
                xOffset="Room:N",
                tooltip=["Room", "Criterion", "Normalized Score"],
            )
            .properties(height=300)
        )
        st.altair_chart(profile_chart, width="stretch")
        st.caption(
            "Values are scaled to [0, 1] within the current eligible set (1.0 = best among eligible rooms, "
            "with cost and distance inverted so higher bars always indicate stronger performance)."
        )


def render_ranked_rooms(ranked: list[dict[str, Any]], weights: dict[str, int]) -> None:
    """Render Top-3 highlight cards, visual analytics, complete results, CSV export, and calculation data."""
    if not ranked:
        st.info("No rooms match your budget. Increase the budget to explore more options.")
        return
    if len(ranked) == 1:
        st.info("Only one room meets your budget. There are no other eligible options to compare.")

    header_col, export_col = st.columns([3, 1])
    with header_col:
        st.subheader(f"Top {min(3, len(ranked))} of {len(ranked)} eligible rooms")
    with export_col:
        st.download_button(
            "Download ranked CSV",
            data=rooms_to_csv(ranked),
            file_name="ranked_rooms.csv",
            mime="text/csv",
            width="stretch",
        )

    _render_top_cards(ranked[:3])
    st.dataframe(format_rooms(ranked[:3]), width="stretch", hide_index=True)
    st.caption(
        "Scores indicate relative preference within the current candidate set, not a probability "
        "of suitability. Tied rooms are displayed by ID. Indistinguishable alternatives receive "
        "a score of 0.5."
    )

    with st.expander("Visual analytics", expanded=True):
        _render_visual_analytics(ranked)

    with st.expander("All results"):
        st.dataframe(format_rooms(ranked), width="stretch", hide_index=True)

    with st.expander("Calculation method and current weights"):
        labels = {key: value[0] for key, value in CRITERIA.items()}
        total = sum(weights.values())
        st.write({labels[key]: f"{value / total:.1%}" for key, value in weights.items()})
        st.write(
            "Filter by budget -> normalize vectors -> apply weights -> identify ideal solutions "
            "using cost/benefit directions -> calculate D+, D- -> C = D- / (D+ + D-)."
        )
        st.dataframe(
            [
                {"ID": room["id"], "D+": room["d_plus"], "D-": room["d_minus"], "C": room["score"]}
                for room in ranked
            ],
            hide_index=True,
        )
