import pandas as pd
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.stop_functions import clean_data, prepare_stops

os.makedirs("data/", exist_ok=True)

STOPS_URL = '''https://www.arcgis.com/sharing/rest/content/items/078f7d987228453ca30cf7a99311d8de/data'''
# Download datasets
stops = pd.read_csv(STOPS_URL)


# Clean datasets removing duplicates and formatting dates
stops = clean_data(stops, "StopDate")


# Save clean datasets
stops.to_csv("data/stops_clean.csv", index=False)


# Data process for analysis
stops_analysis = prepare_stops(stops)

# Save processed datasets
stops_analysis.to_csv("data/stops_analysis.csv", index=False)