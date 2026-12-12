# Berkeley Police Transparency Analysis

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-9/main)

[Project Website](https://ucb-stat159-f26.github.io/final-project-team-9/)

## Overview

This project analyzes public data from the Berkeley Police Department Transparency Hub to examine patterns in police activity across different types of records and interactions.

Our analyses use multiple BPD datasets. We examine Calls for Service to understand how incident type relates to assigned priority, timing, and whether calls are officer initiated or community initiated. We also examine Stop Data to investigate [PLACEHOLDER], and Crime Data to investigate geographic and temporal patterns in reported crime incidents.

## Research Questions

### Calls for Service

1. Which call types are most likely to receive high-priority classifications?
2. How do common call types vary by hour of day and day of week?
3. How do officer initiated and community initiated calls differ in incident type and assigned priority?

### Stop Data

[PLACEHOLDER]

### Crime Data

1. How does the frequency and distribution of reported crime incidents vary across different areas of Berkeley, and are certain areas associated with higher concentrations of specific crime categories?
2. How have reported crime frequencies changed over time in Berkeley, and how do crime patterns vary by hour of day, day of the week, and month across different crime categories?

## Data Sources

The primary data for this project come from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/).

### Calls for Service

The Calls for Service dataset contains incidents entered into BPD's dispatch system. Our analysis uses records from calendar year 2025 and examines call type, source, assigned priority, and timing. The raw timestamps were converted from UTC to Berkeley local time before deriving hour-of-day and day-of-week variables. The final 2025 subset contains 59,950 records.

- [Berkeley Police Transparency Hub — Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats)
- [Berkeley City Auditor — Data Analysis of Berkeley's Police Response](https://berkeleyca.gov/sites/default/files/2022-01/Data-Analysis-Berkeley-Police-Response.pdf)

### Stop Data

[PLACEHOLDER]

### Crime Data

The Crime Data (Arrests) dataset contains crime-related records from BPD. Our analysis examines geographic distributions, offense categories, and temporal patterns from 2016 through 2026. Timestamps were converted from UTC to Berkeley local time before deriving temporal variables. The cleaned dataset contains 107,305 unique crime cases, with temporal analyses restricted to complete calendar years from 2016 through 2025.

- [Berkeley Police Transparency Hub — Crime Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/datasets/4f77ec668f354c24aeabc101cfc23e35/explore)

## Repository Structure

```text
analysis/
    01_call_priority.ipynb
    02_call_timing.ipynb
    03_call_source.ipynb
    [STOP DATA PLACEHOLDER]
    crime_analysis.ipynb

data/
    calls_for_service.csv
    calls_for_service_codebook.md
    crime_cases.csv
    processed/
        calls_for_service_2025.csv
    [PLACEHOLDER]

outputs/
    figures/
        call_type_high_priority.png
        call_type_by_hour.png
        call_type_by_day.png
        call_type_by_source.png
        priority_by_source.png
        crime_annual_trends.png
        crime_by_block.png
        crime_by_hour.png
        crime_by_zip.png
        crime_category_heatmap.png
        crime_category_proportions.png
        crime_monthly_category_heatmap.png
        crime_weekday_hour_heatmap.png
    tables/
        call_type_priority_summary.csv
        call_type_by_hour.csv
        call_type_by_day.csv
        call_type_by_source.csv
        priority_by_source.csv

scripts/
    01_prepare_calls_for_service.py

src/
    __init__.py
    calls_for_service.py
    crime_functions.py

tests/
    test_calls_for_service.py
    test_crime_functions.py

main.ipynb
README.md
environment.yml
Makefile
myst.yml
LICENSE
```

`main.ipynb` summarizes and discusses the main results from each analysis without repeating substantial computation.

The notebooks in `analysis/` contain the detailed analyses, while reusable preprocessing functions are stored separately in `src/`. Generated tables and figures are saved in `outputs/` so they can be reused by the main narrative and project website.

## Setup and Installation

Clone the repository:

```bash
git clone https://github.com/UCB-stat159-f26/final-project-team-9.git
cd final-project-team-9
```

Create the Conda environment:

```bash
conda env create -f environment.yml
conda activate [ENVIRONMENT-NAME]
```

Alternatively:

```bash
make env
```

## Reproducing the Analysis

To run the complete analysis workflow:

```bash
make all
```

This should prepare the required data and execute the project notebooks in the correct order.

Individual analysis notebooks can also be opened and run through JupyterLab.

## Testing

Reusable data-processing functions are tested with `pytest`.

Run the tests from the project root:

```bash
python -m pytest -v
```

The Calls for Service tests are located in:

```text
tests/test_calls_for_service.py
```

They test datetime preparation, year filtering, time-feature creation, call-source classification, and priority classification.

The Crime Data tests are located in:

```text
tests/test_crime_functions.py
```

They test data cleaning, temporal feature extraction, geographic summaries, crime category summaries, and temporal summaries.

[PLACEHOLDER]

## Project Website

The project MyST website can be accessed here:

[PROJECT WEBSITE](https://ucb-stat159-f26.github.io/final-project-team-9/)

The website contains the main project narrative and the individual analysis notebooks.

## Binder

The project can be launched interactively through Binder:

[BINDER LINK](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-9/main)

## Team

- Patrick Abarca
- Apple Mistry
- Obaid Nasri

See `main.ipynb` for author contributions and reflections.


## License

This project is licensed under the BSD 3-Clause License. See `LICENSE` for details.