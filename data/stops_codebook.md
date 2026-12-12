# Stop Data Codebook

## Source

Berkeley Police Department Transparency Hub, Stop Data dataset.

[Source dataset](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data)

This project uses records from January 1, 2024 through May 26, 2026. The cleaned data contains 10,931 person-level records across 10,650 distinct stop IDs. A stop involving more than one person can have multiple rows.

The cleaned records are stored in `data/stops_clean.csv`. The file used in the analysis is `data/stops_analysis.csv`.

## Variables

| Variable | Data Type | Description |
|---|---|---|
| `LEA_Record_ID` | string | Identifier for the stop. Rows associated with the same stop share this identifier. |
| `PersonNum` | integer | Number identifying a person within a stop record. |
| `StopDate` | string | Date of the stop. Parsed as a date during cleaning. |
| `StopTime` | string | Recorded time of the stop. |
| `TypeOfStopDesc` | string | Type of stop, such as vehicle, pedestrian, or bicycle. |
| `PerceivedEthnicity` | string | Ethnicity of the person as perceived by the officer. |
| `PerceivedGender` | string | Gender of the person as perceived by the officer. |
| `PerceivedAge` | integer | Age of the person as estimated by the officer. |
| `CallForService` | string | `Y` or `N` indicating whether the stop was related to a call for service. |
| `WelfareWellnessCheck` | string | `Y` or `N` indicating whether the stop involved a welfare or wellness check. |
| `InfoBasedStop` | string | `Y` or `N` indicating whether the stop was recorded as information based. |
| `TrafficViolationType` | string | Type of traffic violation recorded for the stop. |
| `BasisOfSuspicion` | string | Recorded basis for reasonable suspicion. |
| `ProbableCause` | string | Recorded probable cause information. |
| `ForceActionsTaken` | string | Recorded force actions. A record can list more than one action. |
| `ResultOfStop` | string | Recorded outcome, such as a warning, citation, arrest, or no action. |
| `StopDuration` | integer | Recorded stop duration in minutes. |

## Variables Created During Preprocessing

| Variable | Data Type | Description |
|---|---|---|
| `ForceUsed` | boolean | True when `ForceActionsTaken` has a recorded value. |
| `ForceNoHandcuffs` | boolean | True when at least one force action other than handcuffing or flex cuffing was recorded. |
| `TrafficStop` | boolean | True when `TrafficViolationType` has a recorded value. |
| `ReasonableSuspicion` | boolean | True when `BasisOfSuspicion` has a recorded value. |
| `ProbableCauseStop` | boolean | True when `ProbableCause` has a recorded value. |
| `AgeGroup` | string | Perceived age grouped into ranges, such as `Under 18`, `18-24`, and `65+`. |

## Data Quality Notes

- Duplicate rows were removed, and the analysis uses records with a valid stop date in 2024 or later.
- The analysis uses person-level records. `LEA_Record_ID` and `PersonNum` together identify a row in the cleaned data.
- Some groups had only a few records, especially after splitting the data by both perceived ethnicity and stop reason. A single record can make a large difference in those rates.
- There were 59 records with durations greater than 100 minutes. We limited the histogram to 100 minutes so it was easier to see where most recorded durations fell.