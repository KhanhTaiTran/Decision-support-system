# Run: .\.venv\Scripts\python.exe -m streamlit run app.py (run at root of repo)

from pathlib import Path
import streamlit as st

from housing_dss.data import load_rooms, load_rooms_from_bytes
from housing_dss.topsis import rank_rooms
from housing_dss.ui.preferences import render_preferences
from housing_dss.ui.results import render_ranked_rooms

st.set_page_config(page_title="Student Housing DSS", layout="wide")
st.title("Student Housing Decision Support")
st.caption("Model-driven TOPSIS ranking using synthetic starter data or a custom UTF-8 CSV dataset.")

with st.sidebar:
    st.header("Dataset")
    uploaded_file = st.file_uploader(
        "Upload custom rooms CSV",
        type=["csv"],
        help="Optional. Must follow the schema in data/README.md.",
    )

budget, weights = render_preferences()

try:
    if uploaded_file is not None:
        rooms = load_rooms_from_bytes(uploaded_file.getvalue())
        dataset_label = f"Uploaded dataset: `{uploaded_file.name}` ({len(rooms)} rooms)"
    else:
        rooms = load_rooms(Path(__file__).parent / "data" / "rooms_sample.csv")
        dataset_label = f"Starter dataset: `rooms_sample.csv` ({len(rooms)} synthetic rooms)"
    st.info(dataset_label)
    eligible = [room for room in rooms if room["monthly_cost_vnd"] <= budget]
    ranked = rank_rooms(eligible, weights)
except (ValueError, OSError) as error:
    st.error(str(error))
    st.stop()

render_ranked_rooms(ranked, weights)
