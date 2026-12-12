import pandas as pd
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.stop_functions import calculate_rate, clean_data, prepare_stops

# Test that duplicates are removed and only data from 2024 to present
def test_clean_data():
    df = pd.DataFrame({
        "Date": ["2024-01-01", "2024-01-01", "2023-01-01"],
        "Value": [1, 1, 2]
    })

    result = clean_data(df, "Date")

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
        "LEA_Record_ID": [1, 2],
        "PersonNum": [1, 1],
        "StopDate": ["2024-01-01", "2024-01-01"],
        "StopTime": ["12:00", "13:00"],
        "TypeOfStopDesc": ["Vehicular Stop", "Pedestrian Stop"],
        "PerceivedEthnicity": ["Asian", "White"],
        "PerceivedGender": ["Male", "Female"],
        "PerceivedAge": [20, 35],
        "CallForService": [None, None],
        "WelfareWellnessCheck": [None, None],
        "InfoBasedStop": [None, None],
        "TrafficViolationType": ["Moving violation", None],
        "BasisOfSuspicion": [None, "Matched suspect description"],
        "ProbableCause": [None, None],
        "ForceActionsTaken": ["Handcuffed or flex cuffed", None],
        "ResultOfStop": ["No action", "No action"],
        "StopDuration": [10, 20]
    })

    result = prepare_stops(df)

    assert result["ForceUsed"].tolist() == [True, False]
    assert result["TrafficStop"].tolist() == [True, False]
    assert result["ReasonableSuspicion"].tolist() == [False, True]
    assert result["ProbableCauseStop"].tolist() == [False, False]
    assert result["StopDuration"].tolist() == [10, 20]