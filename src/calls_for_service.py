from pathlib import Path

import pandas as pd


def load_calls_data(path: str | Path) -> pd.DataFrame:
    """Load raw Berkeley Calls for Service data from a CSV file.

    Parameters
    ----------
    path : str or Path
        Path to the raw Calls for Service CSV file.

    Returns
    -------
    pandas.DataFrame
        Raw Calls for Service records.
    """
    return pd.read_csv(path)


def prepare_call_datetimes(data: pd.DataFrame) -> pd.DataFrame:
    """Parse call timestamps and convert them to Berkeley local time.

    Parameters
    ----------
    data : pandas.DataFrame
        Calls for Service data containing a CreateDatetime column.

    Returns
    -------
    pandas.DataFrame
        Copy of the data with a local_datetime column. Invalid timestamps
        are stored as missing values.
    """
    result = data.copy()
    timestamps = pd.to_datetime(
        result["CreateDatetime"],
        utc=True,
        format="mixed",
        errors="coerce",
    )
    result["local_datetime"] = timestamps.dt.tz_convert("America/Los_Angeles")
    return result


def filter_calls_by_year(data: pd.DataFrame, year: int) -> pd.DataFrame:
    """Keep Calls for Service records from one calendar year.

    Parameters
    ----------
    data : pandas.DataFrame
        Calls data containing a local_datetime column.
    year : int
        Calendar year to retain.

    Returns
    -------
    pandas.DataFrame
        Records whose Berkeley-local timestamp falls within the given year.
    """
    mask = data["local_datetime"].dt.year == year
    return data.loc[mask].copy()


def add_time_features(data: pd.DataFrame) -> pd.DataFrame:
    """Add hour and day-of-week variables for temporal analysis.

    Parameters
    ----------
    data : pandas.DataFrame
        Calls data containing a local_datetime column.

    Returns
    -------
    pandas.DataFrame
        Copy of the data with hour and day_of_week columns.
    """
    result = data.copy()
    result["hour"] = result["local_datetime"].dt.hour
    result["day_of_week"] = result["local_datetime"].dt.day_name()
    return result


def classify_call_source(data: pd.DataFrame) -> pd.DataFrame:
    """Group call sources into officer- and community-initiated categories.

    Parameters
    ----------
    data : pandas.DataFrame
        Calls for Service data containing a Source column.

    Returns
    -------
    pandas.DataFrame
        Copy of the data with a source_group column.
    """
    result = data.copy()
    officer_sources = {"Officer Initiated", "On View", "Traffic Stop"}
    community_sources = {"Telephone", "911 Call", "OnLine"}

    result["source_group"] = "Other/Unknown"
    result.loc[result["Source"].isin(officer_sources), "source_group"] = "Officer Initiated"
    result.loc[result["Source"].isin(community_sources), "source_group"] = "Community Initiated"
    return result

def add_priority_features(data: pd.DataFrame) -> pd.DataFrame:
    """Clean priority labels and add documented response-time categories.

    Parameters
    ----------
    data : pandas.DataFrame
        Calls for Service data containing a Priority column.

    Returns
    -------
    pandas.DataFrame
        Copy of the data with priority_clean and priority_group columns.
    """
    result = data.copy()
    priority = result["Priority"].str.strip()
    result["priority_clean"] = priority.replace({"Level": pd.NA})

    groups = {
        "Level 0": "Officer already on scene",
        "Level 1": "Immediate",
        "Level 1F": "Immediate",
        "Level 2": "Within 20 minutes",
        "Level 3": "Within 60 minutes",
        "Level 4": "Within 90 minutes",
        "Level 5": "Within 90 minutes",
        "Level 6": "Within 90 minutes",
        "Level 9": "Within 90 minutes",
    }

    result["priority_group"] = (
        result["priority_clean"].map(groups).fillna("Unspecified")
    )
    return result
