# System Architecture and Implementation Notes

Reference pack for **Chapter 5 (System Architecture & Implementation)** and **Presentation Part 3**.

## 1. Layered Architecture & Data Flow

The application follows a three-subsystem model-driven DSS separation (`app.py` + `src/housing_dss/`):

```text
[CSV Input: rooms_sample.csv or Uploaded UTF-8 CSV]
                        │
                        ▼
      housing_dss.data (load_rooms / load_rooms_from_bytes)
      - Validates columns, IDs, numeric types, and 1-5 scores
                        │
                        ▼
        app.py (Hard Budget Filter: cost <= budget)
                        │
                        ▼
      housing_dss.topsis.rank_rooms(eligible, weights)
      - Pure algorithm (no Streamlit or file I/O)
      - Vector normalization -> weighted matrix -> A+/A- -> D+/D- -> C_i
                        │
                        ▼
     housing_dss.ui (preferences.py & results.py)
     - Sidebar: CSV uploader, budget input, 4 preset buttons, 5 sliders
     - Main view: Top-3 Highlight Cards, Download Ranked CSV,
       Altair Score & Top-3 Profile Charts, Full Table, Calculation Details
```

## 2. Module Responsibilities

| Module | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `app.py` | Streamlit entry point, dataset selection (sample vs uploaded), budget filtering, error boundary | `load_rooms`, `load_rooms_from_bytes`, `rank_rooms` |
| `src/housing_dss/criteria.py` | Single source of truth for criterion labels, cost/benefit flags, default weight, and 4 preset profiles | `CRITERIA`, `DEFAULT_WEIGHT`, `PRESET_PROFILES` |
| `src/housing_dss/data.py` | UTF-8 CSV parsing and strict schema/range validation from file path or uploaded bytes | `REQUIRED_FIELDS`, `load_rooms`, `load_rooms_from_bytes` |
| `src/housing_dss/topsis.py` | Pure vector-normalized TOPSIS ranking engine independent of UI and disk I/O | `rank_rooms` |
| `src/housing_dss/ui/preferences.py` | Sidebar budget input, 4 preset profile callbacks (`Balanced`, `Budget-First`, `Campus-Proximity`, `Comfort & Space`), 5 sliders | `render_preferences`, `_apply_preset` |
| `src/housing_dss/ui/results.py` | Top-3 highlight cards with advantage badges, CSV export serialization, Altair visual analytics, calculation details | `format_rooms`, `rooms_to_csv`, `build_normalized_top3_df`, `render_ranked_rooms` |

## 3. Implemented Features Summary

- **Hard Budget Filter (`FR-03`, `FR-04`):** Excludes rooms above the user's monthly budget before TOPSIS normalization so unaffordable options cannot distort $A^+$ or $A^-$.
- **4 Preset Weight Profiles (`FR-07`):** One-click updates to all five sliders via `st.session_state` callbacks.
- **Custom CSV Upload & Ranked CSV Export (`FR-15`, `FR-16`):** Users can upload any UTF-8 CSV matching `data/README.md` and download `ranked_rooms.csv` with `Rank`, `D+`, `D-`, `TOPSIS score`, and `Source`.
- **Top-3 Highlight Cards & Offline Visual Analytics (`FR-09`):** Cards display rank, score, and relative badges (`Top Match`, `Lowest Cost`, `Closest`, `Largest Area`), paired with offline Altair bar charts for score distribution and normalized Top-3 trade-offs.
- **Explainable Calculation Details (`FR-11`):** Shows normalized weights (%), formula pipeline, and per-room $D^+$, $D^-$, and $C_i$.
