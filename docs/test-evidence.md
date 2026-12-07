# Automated Test and Verification Evidence

Reference pack for **Chapter 6 (Testing & Verification)**.

## 1. Test Execution Summary

Commands executed after the final code edit:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q app.py src tests
```

Observed result:
- **Unit & UI Test Suite:** `Ran 21 tests in 1.082s` — **OK (21/21 passed, 0 failures, 0 errors)**.
- **Bytecode Compilation:** `compileall` exited with code `0` across `app.py`, `src/`, and `tests/`.

## 2. Test Coverage Matrix

| Test File | Test Case | What It Verifies | Requirement |
| :--- | :--- | :--- | :--- |
| `tests/test_data.py` | `test_sample_loads` | 30 synthetic rows load cleanly from `data/rooms_sample.csv` | `FR-01`, `NFR-10` |
| `tests/test_data.py` | `test_sample_ids_and_names` | IDs are `R01`–`R30` in order and room names are unique | `FR-01`, `NFR-10` |
| `tests/test_data.py` | `test_duplicate_id_rejected` | Rejects duplicate IDs with `ValueError` | `FR-02` |
| `tests/test_data.py` | `test_load_rooms_from_bytes_valid_and_invalid_utf8` | Validates uploaded UTF-8 bytes and rejects non-UTF-8 payloads | `FR-02`, `FR-15` |
| `tests/test_data.py` | `test_missing_columns_and_empty_required_fields_rejected` | Rejects missing columns and empty `id`/`name`/`source` | `FR-02` |
| `tests/test_data.py` | `test_invalid_numeric_and_range_values_rejected` | Rejects non-numeric, zero cost/area, negative distance, and out-of-range or decimal scores | `FR-02` |
| `tests/test_topsis.py` | `test_dominant_option_has_ideal_score` | Dominant option gets `1.0`, dominated gets `0.0` | `FR-08` |
| `tests/test_topsis.py` | `test_identical_options_tie_and_sort_by_id` | Tied alternatives receive `0.5` and sort deterministically by ID | `FR-13` |
| `tests/test_topsis.py` | `test_single_and_empty_candidate_sets` | Handles 0 and 1 candidate rooms safely | `FR-14`, `NFR-05` |
| `tests/test_topsis.py` | `test_zero_column_is_safe` | Handles zero-norm columns without division-by-zero | `NFR-05` |
| `tests/test_topsis.py` | `test_weights_change_ranking` | Confirms weight changes flip rankings as expected | `FR-08`, `FR-12` |
| `tests/test_topsis.py` | `test_invalid_weights_and_values` | Rejects all-zero, negative, `NaN`, and `inf` inputs | `FR-06`, `NFR-05` |
| `tests/test_topsis.py` | `test_preset_profiles_sensitivity` | Verifies `Budget-First`, `Campus-Proximity`, and `Comfort & Space` select expected winners | `FR-07`, `FR-08` |
| `tests/test_topsis.py` | `test_worked_example_benchmark_matches_manual_calculation` | Matches `docs/topsis-worked-example.md` ($D^+$, $D^-$, $C_i$) to 5 decimal places | `NFR-04` |
| `tests/test_topsis.py` | `test_dominated_rooms_never_outrank_dominating_rooms` | Confirms `R15 < R03`, `R23 < R06`, `R22 < R07`, `R10 < R08` across all 4 presets | `FR-08` |
| `tests/test_ui.py` | `test_format_rooms_uses_display_labels_and_rounds_score` | Maps internal keys to English UI labels and rounds scores to 4 decimals | `FR-09`, `NFR-07` |
| `tests/test_ui.py` | `test_preset_profiles_contain_expected_names_and_criteria` | Validates all 4 preset profiles sum to 100 | `FR-07` |
| `tests/test_ui.py` | `test_sidebar_preset_buttons_update_sliders` | Simulates clicking all 4 preset buttons in Streamlit `AppTest` | `FR-07`, `FR-12` |
| `tests/test_ui.py` | `test_rooms_to_csv_exports_expected_headers_and_rows` | Verifies ranked CSV export columns and values | `FR-16` |
| `tests/test_ui.py` | `test_build_normalized_top3_df_respects_cost_and_benefit` | Verifies `[0, 1]` normalization for Top-3 visual analytics | `FR-09` |
| `tests/test_ui.py` | `test_app_edge_cases_zero_budget_single_room_and_zero_weights` | End-to-end `AppTest` for `budget = 0`, 1 eligible room, and all-zero weights | `FR-06`, `FR-14`, `NFR-05` |
