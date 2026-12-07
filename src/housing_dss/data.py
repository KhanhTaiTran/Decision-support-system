"""CSV loading and validation for student housing records."""

import csv
import io
import math
from pathlib import Path
from typing import TextIO

from .criteria import CRITERIA

REQUIRED_FIELDS = {"id", "name", "source", *CRITERIA}


def _parse_rooms(stream: TextIO) -> list[dict]:
    """Parse and validate room records from a UTF-8 CSV text stream."""
    reader = csv.DictReader(stream)
    if not REQUIRED_FIELDS.issubset(reader.fieldnames or []):
        raise ValueError("CSV columns are missing. See the schema in data/README.md.")
    rooms, seen = [], set()
    for line, row in enumerate(reader, start=2):
        record = {key: (row.get(key) or "").strip() for key in REQUIRED_FIELDS}
        if "address" in (reader.fieldnames or []):
            record["address"] = (row.get("address") or "").strip()
        if not all(record[key] for key in ("id", "name", "source")):
            raise ValueError(f"Row {line}: ID, name, or source is missing.")
        if record["id"] in seen:
            raise ValueError(f"Row {line}: duplicate ID.")
        seen.add(record["id"])
        for key in CRITERIA:
            try:
                value = float(record[key])
            except ValueError as error:
                raise ValueError(f"Row {line}: {key} must be numeric.") from error
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"Row {line}: {key} must be finite and nonnegative.")
            if key in ("monthly_cost_vnd", "area_m2") and value == 0:
                raise ValueError(f"Row {line}: {key} must be greater than 0.")
            if key.endswith("_score") and (not 1 <= value <= 5 or not value.is_integer()):
                raise ValueError(f"Row {line}: {key} must be an integer from 1 to 5.")
            record[key] = value
        rooms.append(record)
    return rooms


def load_rooms(path: str | Path) -> list[dict]:
    """Load and validate room records from a CSV file path."""
    with open(path, encoding="utf-8-sig", newline="") as file:
        return _parse_rooms(file)


def load_rooms_from_bytes(payload: bytes) -> list[dict]:
    """Load and validate room records from raw UTF-8 CSV bytes."""
    try:
        text = payload.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError("CSV file must be UTF-8 encoded.") from error
    return _parse_rooms(io.StringIO(text, newline=""))
