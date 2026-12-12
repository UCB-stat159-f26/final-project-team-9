import pandas as pd

def clean_crime_data(df):
    """
    Clean and preprocess Berkeley PD crime case data.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw crime dataset containing case identifiers,
        occurrence timestamps, offense categories,
        and geographic information.

    Returns
    -------
    pandas.DataFrame
        Cleaned dataset with standardized ZIP codes,
        local timestamps, and additional temporal variables.
    """
    
    df = df.copy()

    # Remove unnecessary identifier column
    df = df.drop(columns=["ObjectId"], errors="ignore")

    # Remove completely duplicated records
    df = df.drop_duplicates()

    # Convert timestamps to Berkeley local time
    df["Occurred_Datetime"] = pd.to_datetime(
        df["Occurred_Datetime"],
        errors="coerce",
        utc=True
    ).dt.tz_convert("America/Los_Angeles")

    # Standardize ZIP codes
    df["ZIP_Code"] = df["ZIP_Code"].astype("string")

    # Handle missing statute classifications
    df["Statute_Type"] = df["Statute_Type"].fillna("Unknown")

    # Extract temporal variables
    df["Year"] = df["Occurred_Datetime"].dt.year
    df["Month"] = df["Occurred_Datetime"].dt.month
    df["Day_of_Week"] = df["Occurred_Datetime"].dt.day_name()
    df["Hour"] = df["Occurred_Datetime"].dt.hour

    return df.reset_index(drop=True)


def summarize_crime_by_location(df, location="ZIP_Code"):
    """
    Count unique police cases by geographic location.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned crime dataset.
    location : str
        Geographic column used for grouping.

    Returns
    -------
    pandas.Series
        Unique case counts by location, sorted in
        descending order.
    """
    return (
        df.groupby(location)["Case_Number"]
        .nunique()
        .sort_values(ascending=False)
    )


def summarize_crime_by_category(df):
    """
    Count unique police cases by incident type.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned crime dataset.

    Returns
    -------
    pandas.Series
        Unique case counts by incident type, sorted
        in descending order.
    """
    return (
        df.groupby("Incident_Type")["Case_Number"]
        .nunique()
        .sort_values(ascending=False)
    )


def summarize_crime_by_time(df, time_column="Year"):
    """
    Count unique police cases by a temporal variable.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned crime dataset.
    time_column : str
        Temporal column used for grouping, such as
        Year, Month, Day_of_Week, or Hour.

    Returns
    -------
    pandas.Series
        Unique case counts by the selected time variable.
    """
    return (
        df.groupby(time_column)["Case_Number"]
        .nunique()
        .sort_index()
    )
