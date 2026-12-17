# Industrial Equipment Performance and Maintenance Analytics Dashboard

All data is simulated. This project is not deployed at, and uses no data from, any real facility.

## Problem and objectives
Maintenance records are hard to act on in raw form. This dashboard shows which units fail most,
lose most time and cost most, and reports MTBF, MTTR, availability and preventive ratio.

## Technology
Python, Pandas, NumPy, SQLite and SQL, Plotly, Matplotlib, Seaborn, Streamlit.

## Setup and run (VS Code terminal, inside this folder)
    python -m venv venv
    venv\Scripts\activate          (macOS or Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python build_data.py
    streamlit run app.py

## Workflow
1. `data_generator.py` writes the raw CSV: 150 units, 2023 to 2025.
2. `data_cleaning.py` removes duplicates, standardises text and dates, corrects negative downtime,
   fills departments, checks date and hour consistency and flags outliers (IQR). The raw file is unchanged.
3. `database.py` loads three tables: equipment, maintenance_events, data_quality_log.
4. The dashboard reads through SQL, computes KPIs in Pandas and draws the charts.

## Dataset
See `data/data_dictionary.md`. Older units and units with missed preventive work are generated to fail more.

## KPI formulas (selected period)
- Scheduled hours = days in service x daily run hours
- Operating hours = scheduled hours - downtime
- MTBF = operating hours / failures
- MTTR = corrective repair hours / repairs with a recorded time
- Availability = operating hours / scheduled hours x 100
- Failure frequency = failures per unit
- Total cost = sum of recorded costs
- Preventive ratio = preventive work orders / all work orders x 100

Fleet values divide totals by totals. A zero denominator shows "Not defined".

## Analysis and SQL
EDA covers distributions, monthly and yearly trends, and rankings. `database/analysis_queries.sql`
demonstrates SELECT, WHERE, GROUP BY, HAVING, ORDER BY, JOIN and aggregates.

## Dashboard
Six pages with shared filters, CSV exports and a PDF report. The maintenance type filter affects cost,
frequency and downtime only; reliability KPIs use all events.

## Common errors
- `streamlit` not recognised: activate the environment, or run `python -m streamlit run app.py`.
- `ModuleNotFoundError`: run commands from the project folder after installing requirements.
- Database not found: run `python build_data.py`.

## Limitations
Simulated data, so patterns reflect the generator's rules. Status is current, not historical.
Running hours are assumed constant. Downtime is counted in the period in which the event starts.

## Future work
Failure prediction, remaining useful life estimation, real sensor or CMMS data, user login.
