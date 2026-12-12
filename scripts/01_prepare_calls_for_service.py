"""Prepare the 2025 Berkeley Calls for Service dataset for analysis."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.calls_for_service import (
    add_priority_features,
    add_time_features,
    classify_call_source,
    filter_calls_by_year,
    load_calls_data,
    prepare_call_datetimes,
)

RAW_PATH = ROOT / "data/calls_for_service.csv"
OUTPUT_PATH = ROOT / "data/processed/calls_for_service_2025.csv"

def main() -> None:
    """Create and save the cleaned 2025 Calls for Service dataset."""
    data = load_calls_data(RAW_PATH)
    data = prepare_call_datetimes(data)
    data = filter_calls_by_year(data, 2025)
    data = add_time_features(data)
    data = classify_call_source(data)
    data = add_priority_features(data)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(data):,} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
