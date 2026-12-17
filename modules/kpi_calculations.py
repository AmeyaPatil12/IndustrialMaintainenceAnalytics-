"""KPI formulas and summaries. Undefined values are NaN, never zero."""
import numpy as np
import pandas as pd


def divide(a, b):
    return a / b if b else np.nan


def unit_table(units, events, start, end):
    """One row per unit for the period from start to end, inclusive."""
    t = units.copy()
    first = pd.to_datetime(t["Installation_Date"]).clip(lower=pd.Timestamp(start))
    days = ((pd.Timestamp(end) - first).dt.days + 1).clip(lower=0)
    t["Scheduled_Hours"] = days * t["Daily_Run_Hours"]
    corrective = events[events["Maintenance_Type"] == "Corrective"]
    by, cor = events.groupby("Equipment_ID"), corrective.groupby("Equipment_ID")
    for name, series in {"Work_Orders": by.size(), "Failures": cor.size(),
                         "Downtime_Hours": by["Downtime_Hours"].sum(),
                         "Cost": by["Maintenance_Cost"].sum(min_count=1),
                         "Repair_Hours": cor["Repair_Hours"].sum(),
                         "Repairs": cor["Repair_Hours"].count()}.items():
        t[name] = t["Equipment_ID"].map(series)
    counts = ["Work_Orders", "Failures", "Downtime_Hours", "Repair_Hours", "Repairs"]
    t[counts] = t[counts].fillna(0)
    t["Operating_Hours"] = (t["Scheduled_Hours"] - t["Downtime_Hours"]).clip(lower=0)
    t["MTBF"] = t["Operating_Hours"] / t["Failures"].replace(0, np.nan)
    t["MTTR"] = t["Repair_Hours"] / t["Repairs"].replace(0, np.nan)
    t["Availability"] = 100 * t["Operating_Hours"] / t["Scheduled_Hours"].replace(0, np.nan)
    return t


def fleet(t, events):
    """Pooled fleet KPIs (totals divided by totals)."""
    return {"Equipment": len(t), "Failures": int(t["Failures"].sum()),
            "Downtime": t["Downtime_Hours"].sum(), "Cost": events["Maintenance_Cost"].sum(),
            "MTBF": divide(t["Operating_Hours"].sum(), t["Failures"].sum()),
            "MTTR": divide(t["Repair_Hours"].sum(), t["Repairs"].sum()),
            "Availability": 100 * divide(t["Operating_Hours"].sum(), t["Scheduled_Hours"].sum()),
            "PM_Ratio": 100 * divide((events["Maintenance_Type"] == "Preventive").sum(), len(events))}


def fmt(value, unit="", digits=1):
    return "Not defined" if pd.isna(value) else f"{value:,.{digits}f}{unit}"
