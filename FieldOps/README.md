# FieldOps – Operations Intelligence

A Streamlit prototype for monitoring field-visit operations and data quality.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal (usually http://localhost:8501).

## Required CSV format

The uploaded CSV must contain these columns:

`farmer_id, farmer_name, village, visit_date, visit_status`

Allowed statuses: `Completed`, `Pending`, `Rescheduled`.

## Features

- CSV upload and required-column checks
- Missing-field, invalid-date and invalid-status detection
- Duplicate farmer-ID detection
- Village-level completion and visit-status summaries
- Village/status filters
- Rule-based operational attention queue
- Suggested follow-up actions
- Downloadable valid-record and issue reports

## Methodology note

The attention score is a transparent illustrative heuristic:
`2 × pending + rescheduled + (100 − completion %) / 25`.

It is not a validated operational risk model. The included sample records are synthetic and must not be represented as real company or farmer data.

## Suggested project description for a resume

**FieldOps – Operations Intelligence Dashboard:** Built a Python and Streamlit decision-support prototype to validate field-operation records, detect missing and duplicate data, monitor village-level visit KPIs, prioritize follow-ups using transparent business rules, and export data-quality reports.

## Deployment

Push `app.py`, `requirements.txt`, `farmers.csv`, and `README.md` to a GitHub repository. In Streamlit Community Cloud, create an app from that repository and select `app.py` as the entry point.
