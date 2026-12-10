import pandas as pd

from src.calls_for_service import (
    add_time_features,
    classify_call_source,
    filter_calls_by_year,
    prepare_call_datetimes,
)


def test_prepare_call_datetimes():
    data = pd.DataFrame({
        "CreateDatetime": [
            "2025/01/01 08:00:00+00",
            "bad timestamp",
        ]
    })

    result = prepare_call_datetimes(data)

    assert result.loc[0, "local_datetime"].hour == 0
    assert pd.isna(result.loc[1, "local_datetime"])


def test_filter_calls_by_year():
    data = pd.DataFrame({
        "local_datetime": pd.to_datetime([
            "2025-01-01 12:00:00-08:00",
            "2024-12-31 12:00:00-08:00",
        ])
    })

    result = filter_calls_by_year(data, 2025)

    assert len(result) == 1
    assert result.iloc[0]["local_datetime"].year == 2025


def test_add_time_features():
    data = pd.DataFrame({
        "local_datetime": pd.to_datetime([
            "2025-07-04 15:30:00-07:00"
        ])
    })

    result = add_time_features(data)

    assert result.loc[0, "hour"] == 15
    assert result.loc[0, "day_of_week"] == "Friday"


def test_classify_call_source():
    data = pd.DataFrame({
        "Source": [
            "Officer Initiated",
            "911 Call",
            "On View",
            "Telephone",
            None,
        ]
    })

    result = classify_call_source(data)

    assert result["source_group"].tolist() == [
        "Officer Initiated",
        "Community Initiated",
        "Officer Initiated",
        "Community Initiated",
        "Other/Unknown",
    ]


from src.calls_for_service import add_priority_features


def test_add_priority_features():
    data = pd.DataFrame({
        "Priority": [
            "Level 0",
            "Level 1",
            "Level 1F",
            "Level 2",
            "Level 3",
            "Level 4",
            "Level",
        ]
    })

    result = add_priority_features(data)

    assert result["priority_group"].tolist() == [
        "Officer already on scene",
        "Immediate",
        "Immediate",
        "Within 20 minutes",
        "Within 60 minutes",
        "Within 90 minutes",
        "Unspecified",
    ]

    assert pd.isna(result.loc[6, "priority_clean"])

