"""Create and fill the SQLite database."""
import sqlite3
from contextlib import closing
import pandas as pd
from config import DB_PATH, ROOT


def connect():
    return closing(sqlite3.connect(DB_PATH))


def load(df, log):
    units = ["Equipment_ID", "Equipment_Name", "Equipment_Type", "Department",
             "Installation_Date", "Daily_Run_Hours", "Equipment_Status"]
    events = ["Work_Order_ID", "Equipment_ID", "Technician_ID", "Maintenance_Type", "Maintenance_Date",
              "Failure_Date", "Failure_Type", "Event_Date", "Priority", "Repair_Hours",
              "Downtime_Hours", "Maintenance_Cost", "Operating_Hours", "Outlier_Flag"]
    df = df.copy()
    for col in ["Installation_Date", "Maintenance_Date", "Failure_Date", "Event_Date"]:
        df[col] = df[col].dt.strftime("%Y-%m-%d")
    with connect() as con:
        con.executescript((ROOT / "database" / "schema.sql").read_text())
        df[units].drop_duplicates("Equipment_ID").to_sql("equipment", con, if_exists="append", index=False)
        df[events].to_sql("maintenance_events", con, if_exists="append", index=False)
        log.to_sql("data_quality_log", con, if_exists="append", index=False)
        con.commit()
