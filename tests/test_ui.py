import csv
import io
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

from housing_dss.criteria import CRITERIA, PRESET_PROFILES
from housing_dss.ui.results import build_normalized_top3_df, format_rooms, rooms_to_csv


class ResultFormattingTests(unittest.TestCase):
    def test_format_rooms_uses_display_labels_and_rounds_score(self):
        room = {
            "id": "R01",
            "name": "Maple Studio",
            "monthly_cost_vnd": 2500000.0,
            "distance_km": 4.5,
            "area_m2": 18.0,
            "security_score": 3.0,
            "amenities_score": 3.0,
            "score": 0.123456,
        }

        self.assertEqual(
            format_rooms([room]),
            [
                {
                    "ID": "R01",
                    "Room": "Maple Studio",
                    "Total monthly cost (VND)": 2500000.0,
                    "Distance to campus (km)": 4.5,
                    "Floor area (m²)": 18.0,
                    "Security (1–5)": 3.0,
                    "Amenities (1–5)": 3.0,
                    "TOPSIS score": 0.1235,
                }
            ],
        )

    def test_format_rooms_includes_address_when_present(self):
        room = {
            "id": "T02",
            "name": "Rental Room #02 (Linh Xuan)",
            "address": "36C/10 Đường số 16, Phường Linh Xuân, Hồ Chí Minh",
            "monthly_cost_vnd": 3200000.0,
            "distance_km": 2.4,
            "area_m2": 22.0,
            "security_score": 1.0,
            "amenities_score": 4.0,
            "score": 0.65,
        }
        formatted = format_rooms([room])
        self.assertEqual(formatted[0]["Address"], room["address"])


class PresetProfileTests(unittest.TestCase):
    def test_preset_profiles_contain_expected_names_and_criteria(self):
        expected_profiles = {"Balanced", "Budget-First", "Campus-Proximity", "Comfort & Space"}
        self.assertEqual(set(PRESET_PROFILES.keys()), expected_profiles)

        for name, profile in PRESET_PROFILES.items():
            self.assertEqual(set(profile.keys()), set(CRITERIA.keys()))
            self.assertEqual(sum(profile.values()), 100, f"{name} weights must sum to 100")
            for crit, val in profile.items():
                self.assertGreaterEqual(val, 0, f"{name}[{crit}] must be non-negative")

    def test_sidebar_preset_buttons_update_sliders(self):
        app_path = Path(__file__).parent.parent / "app.py"
        at = AppTest.from_file(str(app_path))
        at.run()
        self.assertFalse(at.exception)

        # Default weights
        for key in CRITERIA:
            self.assertEqual(at.sidebar.slider(key=key).value, 20)

        # Click Budget-First
        at.sidebar.button(key="preset_budget_first").click().run()
        self.assertFalse(at.exception)
        for key, expected_val in PRESET_PROFILES["Budget-First"].items():
            self.assertEqual(at.sidebar.slider(key=key).value, expected_val)

        # Click Campus-Proximity
        at.sidebar.button(key="preset_campus_proximity").click().run()
        self.assertFalse(at.exception)
        for key, expected_val in PRESET_PROFILES["Campus-Proximity"].items():
            self.assertEqual(at.sidebar.slider(key=key).value, expected_val)

        # Click Comfort & Space
        at.sidebar.button(key="preset_comfort_space").click().run()
        self.assertFalse(at.exception)
        for key, expected_val in PRESET_PROFILES["Comfort & Space"].items():
            self.assertEqual(at.sidebar.slider(key=key).value, expected_val)

        # Click Balanced
        at.sidebar.button(key="preset_balanced").click().run()
        self.assertFalse(at.exception)
        for key, expected_val in PRESET_PROFILES["Balanced"].items():
            self.assertEqual(at.sidebar.slider(key=key).value, expected_val)


class ExportAndEdgeCaseTests(unittest.TestCase):
    def test_rooms_to_csv_exports_expected_headers_and_rows(self):
        ranked = [
            {
                "id": "R03",
                "name": "Campus View Studio",
                "monthly_cost_vnd": 4000000.0,
                "distance_km": 0.8,
                "area_m2": 26.0,
                "security_score": 5.0,
                "amenities_score": 5.0,
                "d_plus": 0.092105,
                "d_minus": 0.194799,
                "score": 0.678969,
                "source": "synthetic",
            }
        ]
        csv_text = rooms_to_csv(ranked)
        rows = list(csv.DictReader(io.StringIO(csv_text)))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["Rank"], "1")
        self.assertEqual(rows[0]["ID"], "R03")
        self.assertEqual(rows[0]["TOPSIS score"], "0.678969")
        self.assertEqual(rows[0]["Source"], "synthetic")

    def test_build_normalized_top3_df_respects_cost_and_benefit(self):
        ranked = [
            {
                "id": "A",
                "name": "Best Cost",
                "monthly_cost_vnd": 2000000.0,
                "distance_km": 1.0,
                "area_m2": 30.0,
                "security_score": 5.0,
                "amenities_score": 5.0,
            },
            {
                "id": "B",
                "name": "Worst Cost",
                "monthly_cost_vnd": 4000000.0,
                "distance_km": 5.0,
                "area_m2": 15.0,
                "security_score": 3.0,
                "amenities_score": 3.0,
            },
        ]
        df = build_normalized_top3_df(ranked)
        a_cost = df[(df["Room"] == "#1 A (Best Cost)") & (df["Criterion"] == "Low Cost")]["Normalized Score"].iloc[0]
        b_cost = df[(df["Room"] == "#2 B (Worst Cost)") & (df["Criterion"] == "Low Cost")]["Normalized Score"].iloc[0]
        self.assertEqual(a_cost, 1.0)
        self.assertEqual(b_cost, 0.0)

    def test_app_edge_cases_zero_budget_single_room_and_zero_weights(self):
        app_path = Path(__file__).parent.parent / "app.py"

        # 1. Budget = 0 -> empty eligible set message, no exception
        at = AppTest.from_file(str(app_path)).run()
        at.sidebar.number_input[0].set_value(0).run()
        self.assertFalse(at.exception)
        self.assertTrue(any("No rooms match your budget" in msg.value for msg in at.info))

        # 2. Budget = 1,900,000 -> single eligible room (R14), no exception
        at.sidebar.number_input[0].set_value(1900000).run()
        self.assertFalse(at.exception)
        self.assertTrue(any("Only one room meets your budget" in msg.value for msg in at.info))

        # 3. All weights = 0 -> graceful st.error, no unhandled exception
        at = AppTest.from_file(str(app_path)).run()
        for key in CRITERIA:
            at.sidebar.slider(key=key).set_value(0)
        at.run()
        self.assertFalse(at.exception)
        self.assertTrue(any("positive total" in err.value for err in at.error))

