# Calls for Service Data Codebook

## Source

Berkeley Police Department Transparency Hub, Calls for Service dataset.

Source dataset:
https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3be134af40954e19a3d308779a65f175_0/explore

The raw dataset contains Calls for Service records from June 2022 through December 2026. This project uses calendar year 2025 for the Calls for Service analysis.

## Variables

| Variable | Raw Data Type | Description |
|---|---|---|
| `Incident_Number` | string | Identifier associated with the incident or call. |
| `CreateDatetime` | string | Timestamp when the call was created. Converted to Berkeley local time during preprocessing. |
| `Call_Type` | string | BPD classification describing the type of call or incident. |
| `Source` | string | Source of the call, such as Telephone, 911 Call, Officer Initiated, or OnLine. |
| `Progress` | string | Status or timing classification of the call. |
| `Priority` | string | Priority classification assigned to the call. |
| `Dispositions` | string | Recorded disposition or outcome information. |
| `Block_Address` | string | Block-level address associated with the incident. |
| `City` | string | City associated with the incident. |
| `ZIP_Code` | float64 | ZIP code associated with the incident; stored numerically because values may be missing. |
| `NonBerkeley_Address` | string | Address information for incidents outside Berkeley. |
| `ObjectId` | float64 | Numeric record identifier from the source dataset. |

## Data Quality Notes

- One record in the complete raw dataset has an invalid `CreateDatetime` value of `2`.
- The invalid timestamp occurs outside the 2025 analysis period.
- Raw timestamps are stored in UTC and will be converted to `America/Los_Angeles` before deriving hour or day of week.
- `Source` contains a small number of rare categories in addition to Telephone, 911 Call, Officer Initiated, and OnLine.
- `Priority` contains irregular values such as `Level` and `Level 1F` in addition to standard numbered priority levels.
# Calls for Service Data Codebook

## Source

Berkeley Police Department Transparency Hub, Calls for Service dataset.

Source dataset:
https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/3be134af40954e19a3d308779a65f175_0/explore

The raw dataset contains Calls for Service records from June 2022 through December 2026. This project uses calendar year 2025 for the Calls for Service analysis.

## Variables

| Variable | Raw Data Type | Description |
|---|---|---|
| `Incident_Number` | string | Identifier associated with the incident or call. |
| `CreateDatetime` | string | Timestamp when the call was created. Converted to Berkeley local time during preprocessing. |
| `Call_Type` | string | BPD classification describing the type of call or incident. |
| `Source` | string | Source of the call, such as Telephone, 911 Call, Officer Initiated, or OnLine. |
| `Progress` | string | Status or timing classification of the call. |
| `Priority` | string | Priority classification assigned to the call. |
| `Dispositions` | string | Recorded disposition or outcome information. |
| `Block_Address` | string | Block-level address associated with the incident. |
| `City` | string | City associated with the incident. |
| `ZIP_Code` | float64 | ZIP code associated with the incident; stored numerically because values may be missing. |
| `NonBerkeley_Address` | string | Address information for incidents outside Berkeley. |
| `ObjectId` | float64 | Numeric record identifier from the source dataset. |

## Data Quality Notes

- One record in the complete raw dataset has an invalid `CreateDatetime` value of `2`.
- The invalid timestamp occurs outside the 2025 analysis period.
- Raw timestamps are stored in UTC and will be converted to `America/Los_Angeles` before deriving hour or day of week.
- `Source` contains a small number of rare categories in addition to Telephone, 911 Call, Officer Initiated, and OnLine.
- `Priority` contains irregular values such as `Level` and `Level 1F` in addition to standard numbered priority levels.
