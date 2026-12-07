# Student Housing Decision Support System

A model-driven Decision Support System (DSS) using vector-normalized TOPSIS for multi-criteria student accommodation selection. Developed for the Information Systems Management (ISM) course at International University (VNU-HCM).

## Key Features

- **Hard Budget Filtering:** Excludes rooms exceeding the student's maximum monthly budget (VND) before normalization and ranking.
- **Vector-Normalized TOPSIS Engine:** Evaluates five criteria across cost (`monthly_cost_vnd`, `distance_km`) and benefit (`area_m2`, `security_score`, `amenities_score`) directions.
- **4 Preset Weight Profiles:** One-click sensitivity switching between `Balanced`, `Budget-First`, `Campus-Proximity`, and `Comfort & Space`, alongside fine-grained 0–100 sliders.
- **Custom CSV Upload & Ranked Export:** Upload any UTF-8 CSV matching `data/README.md` (with optional `address` display support) and download the full ranked results (`Rank`, `D+`, `D-`, `TOPSIS score`, `Source`) as CSV.
- **Top-3 Highlight Cards & Visual Analytics:** Displays Top-3 recommendation cards with advantage badges (`Top Match`, `Lowest Cost`, `Closest`, `Largest Area`) and offline Altair charts for score ranking and normalized Top-3 trade-offs.
- **Explainable Results:** Exposes normalized weights (%) and per-room $D^+$, $D^-$, and relative closeness score $C_i$ in the calculation breakdown.

## Datasets

| File | Description | Use Case |
| :--- | :--- | :--- |
| [data/rooms_sample.csv](data/rooms_sample.csv) | 30 synthetic rooms (`R01`–`R30`, `source=synthetic`) | Default starter dataset, mathematical benchmark, and automated tests |
| [data/rooms_real_thuduc.csv](data/rooms_real_thuduc.csv) | 20 public listings in Thu Duc (`T01`–`T20`, `source=phongtro123`) with street `address`, `source_url`, and `collected_date` | Real-world upload demonstration (`FR-15`) |

See [data/README.md](data/README.md) for the required CSV schema and the 1–5 scoring rubric for security and amenities.

## Local Setup

Install Python 3.11 or later and Git, then run in PowerShell:

```powershell
git clone https://github.com/KhanhTaiTran/Decision-support-system.git
cd Decision-support-system
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS/Linux, replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`. Stop the app with `Ctrl+C`.

## Verification & Checks

Run the automated test suite and bytecode compilation check before committing:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q app.py src tests
```

## Project Structure

```text
app.py                          # Streamlit entry point, CSV upload, and budget filter
src/housing_dss/
  criteria.py                   # Criterion labels, directions, and 4 preset profiles
  data.py                       # CSV loading and schema/range validation
  topsis.py                     # Pure vector-normalized TOPSIS ranking engine
  ui/
    preferences.py              # Sidebar budget, preset buttons, and weight sliders
    results.py                  # Top-3 cards, Altair charts, CSV export, and details
data/
  rooms_sample.csv              # 30 synthetic rooms (baseline dataset)
  rooms_real_thuduc.csv         # 20 real Thu Duc listings with addresses
  README.md                     # Data schema and 1–5 scoring rubric
tests/                          # Unit, benchmark, edge-case, and Streamlit AppTest suite
docs/
  team-guide.md                 # Full team onboarding guide for report, slides, and demo
  plan.md                       # Revised project plan (1 solo coder + 3 report/present)
  topsis-worked-example.md      # Verified 3-room manual TOPSIS benchmark
  sensitivity-results.md        # Preset, budget, and dominated-room sensitivity tables
  architecture-notes.md         # Layered architecture, DFD, and module summary
  test-evidence.md              # Automated test coverage and execution summary
  data-validation.md            # Baseline dataset validation report
  report/                       # Academic report chapters (Markdown drafts)
.github/workflows/tests.yml     # CI checks on pushes and pull requests
```

## Team & Responsibilities

- **Trần Khánh Tài:** All codebase implementation (`app.py`, `src/housing_dss/`, `tests/`), CI checks, technical evidence pack, backup demo video, and Architecture/Implementation presentation.
- **Hồ Ngọc An:** Requirements, data validation rubric, Report Lead (Chapters 1–3, final 25–35 page PDF compilation), and Problem/Requirements/Data presentation.
- **Châu Thành Phát:** Chapter 4 (TOPSIS mathematical modeling & 3-room worked example) and Methodology presentation.
- **Trần Việt Trung:** Chapters 6–8 (Testing, Sensitivity Analysis, Limitations & Future Work, Conclusion), Master Slide Deck (18–20 slides), live demo execution, and Results/Conclusion presentation.

All application text, code identifiers, commit messages, and academic report/presentation materials are written in English (preserving team members' names as provided).

## Documentation

- [Team Onboarding & Delivery Guide](docs/team-guide.md)
- [Revised Project Plan](docs/plan.md)
- [TOPSIS 3-Room Worked Example](docs/topsis-worked-example.md)
- [Sensitivity Analysis & Dominance Results](docs/sensitivity-results.md)
- [System Architecture & Implementation Notes](docs/architecture-notes.md)
- [Automated Test Evidence](docs/test-evidence.md)
- [Dataset Schema & Scoring Rubric](data/README.md)

## Scope

**Outside scope:** User authentication, payment processing, automated live web scraping, and live map/geocoding APIs (documented as Future Work in Chapter 7).

## References

- [Streamlit: Create an app](https://docs.streamlit.io/get-started/tutorials/create-an-app)
- [Towards Explainable TOPSIS](https://arxiv.org/abs/2306.07706)
