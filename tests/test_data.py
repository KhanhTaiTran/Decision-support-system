from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from housing_dss.data import load_rooms, load_rooms_from_bytes


class DataTests(unittest.TestCase):
    def test_sample_loads(self):
        rooms = load_rooms(Path(__file__).resolve().parents[1] / "data" / "rooms_sample.csv")
        self.assertEqual(len(rooms), 30)
        self.assertTrue(all(room["source"] == "synthetic" for room in rooms))

    def test_real_thuduc_dataset_loads_with_addresses(self):
        rooms = load_rooms(Path(__file__).resolve().parents[1] / "data" / "rooms_real_thuduc.csv")
        self.assertEqual(len(rooms), 20)
        self.assertTrue(all(room["source"] == "phongtro123" for room in rooms))
        self.assertTrue(all(room.get("address") for room in rooms))

    def test_sample_ids_and_names(self):
        rooms = load_rooms(Path(__file__).resolve().parents[1] / "data" / "rooms_sample.csv")
        self.assertEqual([room["id"] for room in rooms], [f"R{i:02d}" for i in range(1, 31)])
        self.assertEqual(len({room["name"] for room in rooms}), len(rooms))

    def test_duplicate_id_rejected(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "rooms.csv"
            path.write_text(
                "id,name,source,monthly_cost_vnd,distance_km,area_m2,security_score,amenities_score\n"
                "A,Room,synthetic,100,1,20,3,3\nA,Room,synthetic,200,2,30,4,4\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "duplicate ID"):
                load_rooms(path)

    def test_load_rooms_from_bytes_valid_and_invalid_utf8(self):
        payload = (
            "id,name,source,monthly_cost_vnd,distance_km,area_m2,security_score,amenities_score\n"
            "U01,Custom Room,custom,2500000,1.5,20,4,4\n"
        ).encode("utf-8")
        rooms = load_rooms_from_bytes(payload)
        self.assertEqual(len(rooms), 1)
        self.assertEqual(rooms[0]["id"], "U01")

        with self.assertRaisesRegex(ValueError, "UTF-8"):
            load_rooms_from_bytes(b"\xff\xfe\x00\x00")

    def test_missing_columns_and_empty_required_fields_rejected(self):
        missing_col = b"id,name,monthly_cost_vnd,distance_km,area_m2,security_score,amenities_score\nA,Room,100,1,20,3,3\n"
        with self.assertRaisesRegex(ValueError, "CSV columns are missing"):
            load_rooms_from_bytes(missing_col)

        empty_name = (
            b"id,name,source,monthly_cost_vnd,distance_km,area_m2,security_score,amenities_score\n"
            b"A,,synthetic,100,1,20,3,3\n"
        )
        with self.assertRaisesRegex(ValueError, "ID, name, or source is missing"):
            load_rooms_from_bytes(empty_name)

    def test_invalid_numeric_and_range_values_rejected(self):
        header = "id,name,source,monthly_cost_vnd,distance_km,area_m2,security_score,amenities_score\n"
        cases = [
            ("A,Room,synthetic,abc,1,20,3,3\n", "must be numeric"),
            ("A,Room,synthetic,0,1,20,3,3\n", "must be greater than 0"),
            ("A,Room,synthetic,100,1,0,3,3\n", "must be greater than 0"),
            ("A,Room,synthetic,100,-0.5,20,3,3\n", "finite and nonnegative"),
            ("A,Room,synthetic,100,1,20,6,3\n", "integer from 1 to 5"),
            ("A,Room,synthetic,100,1,20,3,3.5\n", "integer from 1 to 5"),
        ]
        for row, expected_msg in cases:
            with self.subTest(row=row):
                with self.assertRaisesRegex(ValueError, expected_msg):
                    load_rooms_from_bytes((header + row).encode("utf-8"))
