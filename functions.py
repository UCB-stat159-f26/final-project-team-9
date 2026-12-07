import pandas as pd


def clean_data(df, columns, date_column):
    """
    Removes duplicates, selects relevant columns, and formats dates.

    Parameters:
        df (pd.DataFrame): Original dataframe.
        columns (list): Columns to keep.
        date_column (str): Name of the date column.

    Returns:
        pd.DataFrame: Cleaned dataframe.
    """
    df = df.drop_duplicates()
    df = df[columns].copy()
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
    Creates boolean columns for force actions and stop reasons.

    df (pd.DataFrame): Cleaned stop dataframe.

    Returns:
        pd.DataFrame: Stop dataframe with additional boolean columns.
    """
    df = df.copy()

    df["ForceUsed"] = df["ForceActionsTaken"].notna()
    df["TrafficStop"] = df["TrafficViolationType"].notna()
    df["ReasonableSuspicion"] = df["BasisOfSuspicion"].notna()
    df["ProbableCauseStop"] = df["ProbableCause"].notna()
    df["ForceNoHandcuffs"] = (
        df["ForceActionsTaken"].notna() &
        (df["ForceActionsTaken"] != "Handcuffed or flex cuffed")
        )

    return df