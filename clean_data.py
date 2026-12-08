import pandas as pd
import os
from functions import clean_data

os.makedirs("data/processed", exist_ok=True)
os.makedirs("data/clean", exist_ok=True)

# Download datasets
stops = pd.read_csv(STOPS_URL)
force = pd.read_csv(FORCE_URL)
calls = pd.read_csv(CALLS_URL)

# Clean datasets removing duplicates and formatting dates
stops = clean_data(stops, "StopDate")
force = clean_data(force, "OccurredDate")
calls = clean_data(calls, "CreateDatetime")

# Save clean datasets
stops.to_csv("data/clean/stops.csv", index=False)
force.to_csv("data/clean/force.csv", index=False)
calls.to_csv("data/clean/calls.csv", index=False)

# Data process for analysis
stops_analysis = prepare_stops(stops)

# Save processed datasets
stops_analysis.to_csv("data/processed/stops_analysis.csv", index=False)