# Student Housing Decision Support System

A Model-driven Decision Support System (DSS) using vector-normalized TOPSIS for multi-criteria student accommodation selection. Developed for the Information Systems Management (ISM) course at International University (VNU-HCM).

### Project Delivery Pipeline (Target: December 12, 2026):
- **Phase 1 (Core Essentials):** Preset weight profiles (4 profiles), custom CSV upload & export, Top-3 visual highlight cards, manual mathematical benchmark, and 100% test automation.
- **Phase 2 (Visual Analytics & Scope Freeze):** Offline Altair visual analytics (Top-3 comparison & score charts). Web scraping and live map/geocoding APIs remain out of scope (documented as Future Work in Chapter 7).
- **Phase 3 (Final Delivery):** 25–35 page academic report (PDF), 18–20 slide presentation deck (20 min), offline video demo, and final seminar defense on **December 12, 2026**.

## Local setup

Install Python 3.11 or later and Git. Run these commands in PowerShell:

```powershell
git clone https://github.com/KhanhTaiTran/Decision-support-system.git
cd Decision-support-system
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS/Linux, replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`.
Virtual environment activation is optional. Stop the application with Ctrl+C.

On Windows, use the official Python distribution from python.org. If `python` resolves to MSYS2/Git Bash and creates `.venv/bin` instead of `.venv/Scripts`, use `py -3 -m venv .venv` with the official Python installation to avoid compiling dependencies from source.

## Project structure

```text
app.py                       # Streamlit interface and integration
src/housing_dss/
  criteria.py                # Labels, units, and cost/benefit directions
  data.py                    # CSV loading and validation
  topsis.py                  # Ranking algorithm independent of the UI
  ui/                        # Streamlit presentation modules
    preferences.py           # Budget and priority controls in the sidebar
    results.py               # Ranked-room tables and calculation details
data/
  rooms_sample.csv           # Thirty synthetic rooms for the starter demo
  README.md                  # Data schema and scoring rubric
tests/                       # Algorithm and data tests
docs/                        # Methodology, report, slides, and demo materials
.github/workflows/tests.yml  # Automated checks on pushes and pull requests
```

## Module ownership

- **Trần Khánh Tài**: all codebase implementation (`app.py`, `src/housing_dss/`, `tests/`), CI checks, technical evidence pack (`docs/topsis-worked-example.md`, `docs/sensitivity-results.md`, `docs/test-evidence.md`, `docs/architecture-notes.md`), backup demo video, and Architecture/Implementation presentation.
- **Hồ Ngọc An**: requirements, data validation rubric, Report Lead (Chapters 1–3, final 25–35 page PDF compilation), and Problem/Requirements/Data presentation.
- **Châu Thành Phát**: Chapter 4 (TOPSIS mathematical modeling & 3-room worked example using the verified benchmark) and Methodology presentation.
- **Trần Việt Trung**: Chapters 6–8 (Testing, Sensitivity Analysis, Limitations & Future Work, Conclusion), Master Slide Deck (18–20 slides), live demo execution, and Results/Conclusion presentation.

All project documentation, interface text, messages, comments, and presentation materials must be written in English. Preserve team members' names as provided.

### Documentation & Planning Links
- [Revised Project Plan (Solo Coder + Report/Presentation Team)](docs/plan.md)
- [Report Structure & Seminar Presentation Guidelines](docs/README.md)
- [Dataset Schema & Scoring Rubric](data/README.md)

## Branches and pull requests

Create a separate branch for each task:

```powershell
git switch main
git pull --ff-only
git switch -c feat/topsis-sensitivity
# Edit files and run tests before committing.
git add src/housing_dss/topsis.py tests/test_topsis.py
git commit -m "Add sensitivity comparison"
git push -u origin feat/topsis-sensitivity
```

Open a pull request into `main`, request a teammate's review, and wait for CI to pass before merging. Do not force-push to `main`. The repository owner must invite the other three members through GitHub Settings → Collaborators.

## Checks before pushing

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q app.py src tests
```

## Project Scope & Implementation Status

The application provides:
- Hard budget filtering before TOPSIS ranking.
- Five adjustable criterion weights with automatic vector normalization.
- TOPSIS ranking showing top 3 options, all eligible results, and calculation details ($D^+$, $D^-$, and relative closeness score $C_i$).
- A verified baseline dataset of 30 synthetic rooms with explicit scoring rubrics.

**Key tasks before final seminar:**
- Verify an independently hand-calculated 3-room example (`docs/topsis-worked-example.md`).
- Provide 4 preset weight profiles (`Balanced`, `Budget-First`, `Campus-Proximity`, `Comfort & Space`) for instant sensitivity demonstration.
- Add CSV export of ranked results and custom CSV upload support.
- Add Top-3 highlight cards and offline visual analytics charts.
- Finalize the complete 25–35 page academic report (PDF) and 20-minute presentation slides (18–20 slides).
- Record an offline demonstration video backup.

**Explicitly outside scope:** User authentication, payment processing, web scraping, and live map/geocoding APIs.

## References

- [Streamlit: Create an app](https://docs.streamlit.io/get-started/tutorials/create-an-app)
- [Towards Explainable TOPSIS](https://arxiv.org/abs/2306.07706)
