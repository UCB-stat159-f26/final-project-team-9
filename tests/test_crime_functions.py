import pandas as pd

from src.crime_functions import (
    clean_crime_data,
    summarize_crime_by_location,
    summarize_crime_by_category,
    summarize_crime_by_time
)


def test_clean_crime_data():
    """Test data cleaning and temporal variable extraction."""
    df = pd.DataFrame({
        "Case_Number": ["A", "B"],
        "Occurred_Datetime": [
            "2025/01/01 18:00:00+00",
            None
        ],
        "ZIP_Code": [94704, 94703],
        "Statute_Type": ["Penal Code", None],
        "ObjectId": [1, 2]
    })

    result = clean_crime_data(df)

    assert "ObjectId" not in result.columns
    assert result["ZIP_Code"].iloc[0] == "94704"
    assert result["Statute_Type"].iloc[1] == "Unknown"
    assert result["Year"].iloc[0] == 2025
    assert result["Month"].iloc[0] == 1
    assert result["Hour"].iloc[0] == 10
    assert pd.isna(result["Occurred_Datetime"].iloc[1])
    assert len(result) == 2
    assert "ObjectId" in df.columns


def test_summarize_crime_by_location():
    """Test geographic counts without double-counting cases."""
    df = pd.DataFrame({
        "Case_Number": ["A", "A", "B", "C"],
        "ZIP_Code": ["94704", "94704", "94704", "94703"]
    })

    result = summarize_crime_by_location(df)

    assert result["94704"] == 2
    assert result["94703"] == 1
    assert result.sum() == 3


def test_summarize_crime_by_category():
    """Test unique case counts by incident category."""
    df = pd.DataFrame({
        "Case_Number": ["A", "A", "B", "C"],
        "Incident_Type": [
            "Theft", "Theft", "Theft", "Burglary"
        ]
    })

    result = summarize_crime_by_category(df)

    assert result["Theft"] == 2
    assert result["Burglary"] == 1
    assert result.sum() == 3


def test_summarize_crime_by_time():
    """Test temporal counts and missing-value handling."""
    df = pd.DataFrame({
        "Case_Number": ["A", "A", "B", "C", "D"],
        "Year": [2024, 2024, 2024, 2025, None]
    })

    result = summarize_crime_by_time(df, "Year")

    assert result[2024] == 2
    assert result[2025] == 1
    assert result.sum() == 3