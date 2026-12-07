import pandas as pd
from functions import clean_data, calculate_rate, prepare_stops

# Test that duplicates are removed and only data from 2024 to present
def test_clean_data():
    df = pd.DataFrame({
        "Date": ["2024-01-01", "2024-01-01", "2023-01-01"],
        "Value": [1, 1, 2]
    })

    result = clean_data(df, ["Date", "Value"], "Date")

    assert len(result) == 1
    assert result["Date"].dt.year.iloc[0] == 2024

# Test that the correct proportion is calculated for each group
def test_calculate_rate():
    df = pd.DataFrame({
        "Group": ["A", "A", "B", "B"],
        "ForceUsed": [True, False, True, True]
    })

    result = calculate_rate(df, "Group", "ForceUsed")

    assert result["A"] == 50
    assert result["B"] == 100

# Test that boolean columns correctly identify force actions and stop reasons
def test_prepare_stops():
    df = pd.DataFrame({
        "ForceActionsTaken": ["Handcuffed or flex cuffed", None],
        "TrafficViolationType": ["Moving violation", None],
        "BasisOfSuspicion": [None, "Matched suspect description"],
        "ProbableCause": [None, None],
        "PerceivedAge": [20, 35]
    })

    result = prepare_stops(df)

    assert result["ForceUsed"].tolist() == [True, False]
    assert result["TrafficStop"].tolist() == [True, False]
    assert result["ReasonableSuspicion"].tolist() == [False, True]
    assert result["ProbableCauseStop"].tolist() == [False, False]