import pandas as pd
import numpy as np


def clean_data(df, date_column):
    """
    Removes duplicates and formats dates.
    
    Parameters:
        df (pd.DataFrame): Original dataframe.
        date_column (str): Name of the date column.
    Returns:
        pd.DataFrame: Cleaned dataframe.
    """
    df = df.drop_duplicates().copy()
    df[date_column] = pd.to_datetime(df[date_column], errors="coerce")
    df = df[df[date_column].dt.year >= 2024]
    return df

def calculate_rate(df, group, column):
    """
    Calculates the proportion of observations with a given outcome.
    
    df (pd.DataFrame): Dataframe containing the data.
    group (str or list): Columns to group by.
    column (str): Boolean outcome column.
    
    Returns:
        pd.Series: Percentages by group.
    """
    return df.groupby(group)[column].mean() * 100

def prepare_stops(df):
    """
    Filters relevant columns and creates boolean columns for force actions and stop reasons.

    df (pd.DataFrame): Cleaned stop dataframe.

    Returns:
        pd.DataFrame: Stop dataframe filtered for relevant columns with additional boolean columns.
    """
    columns = [
        "LEA_Record_ID", "PersonNum", "StopDate", "StopTime",
        "TypeOfStopDesc", "PerceivedEthnicity", "PerceivedGender",
        "PerceivedAge", "CallForService", "WelfareWellnessCheck",
        "InfoBasedStop", "TrafficViolationType", "BasisOfSuspicion",
        "ProbableCause", "ForceActionsTaken", "ResultOfStop", "StopDuration"
    ]
    df = df[columns].copy()

    df["ForceUsed"] = df["ForceActionsTaken"].notna()
    df["TrafficStop"] = df["TrafficViolationType"].notna()
    df["ReasonableSuspicion"] = df["BasisOfSuspicion"].notna()
    df["ProbableCauseStop"] = df["ProbableCause"].notna()
    df["ForceNoHandcuffs"] = (
        (df["ForceActionsTaken"].notna()) &
        (df["ForceActionsTaken"] != "Handcuffed or flex cuffed")
            )
    df["AgeGroup"] = pd.cut(
        df["PerceivedAge"],
        bins=[0, 17, 24, 34, 44, 54, 64, np.inf],
        labels=["Under 18", "18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
            )
    return df