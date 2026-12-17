"""Clean the raw file. The raw CSV is read only and never overwritten."""
import pandas as pd
from config import RAW_CSV, CLEAN_CSV, QUALITY_CSV


def parse_dates(s):
    iso = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
    return iso.fillna(pd.to_datetime(s, format="%d-%m-%Y", errors="coerce"))


def flag_outliers(df, col):
    """IQR rule within equipment type and maintenance type."""
    def rule(s):
        q1, q3 = s.quantile([0.25, 0.75])
        return (s > q3 + 1.5 * (q3 - q1)).astype(float)
    return df.groupby(["Equipment_Type", "Maintenance_Type"])[col].transform(rule).astype(bool)


def clean():
    df = pd.read_csv(RAW_CSV)
    log = []

    def note(check, count, action):
        log.append({"Check": check, "Records": int(count), "Action": action})

    note("Records before cleaning", len(df), "Loaded")
    for col in df.columns:
        if col not in ("Failure_Date", "Failure_Type") and df[col].isna().any():
            note(f"Missing {col}", df[col].isna().sum(), "See treatment rows below")
    dup = df.duplicated("Work_Order_ID")
    note("Duplicate work orders", dup.sum(), "Removed")
    df = df[~dup].copy()

    names = {t.lower(): t for t in ["Pump", "Motor", "Compressor", "Generator", "Heat Exchanger", "Cooling Fan"]}
    fixed = df["Equipment_Type"].str.strip().str.lower().map(names)
    note("Inconsistent equipment type text", (fixed != df["Equipment_Type"]).sum(), "Standardised")
    df["Equipment_Type"] = fixed

    alt = df["Maintenance_Date"].str.match(r"\d{2}-\d{2}-\d{4}")
    note("Non-standard date format", alt.sum(), "Converted to date type")
    for col in ["Installation_Date", "Failure_Date", "Maintenance_Date"]:
        df[col] = parse_dates(df[col])

    known = df.dropna(subset=["Department"]).groupby("Equipment_ID")["Department"].first()
    missing = df["Department"].isna().sum()
    df["Department"] = df["Department"].fillna(df["Equipment_ID"].map(known))
    note("Department treatment", missing, "Filled from other records of the same unit")

    negative = df["Downtime_Hours"] < 0
    note("Negative downtime", negative.sum(), "Sign corrected")
    df["Downtime_Hours"] = df["Downtime_Hours"].abs()
    df["Technician_ID"] = df["Technician_ID"].fillna("Unassigned")
    df["Priority"] = df["Priority"].fillna("Not recorded")
    note("Missing cost and repair hours", df[["Maintenance_Cost", "Repair_Hours"]].isna().sum().sum(),
         "Left blank and excluded from sums and averages")

    wrong = ((df["Repair_Hours"] > df["Downtime_Hours"]) |
             (df["Failure_Date"] > df["Maintenance_Date"]) |
             (df["Failure_Date"] < df["Installation_Date"]))
    note("Consistency check failures", wrong.sum(), "Removed")
    df = df[~wrong].copy()

    df["Event_Date"] = df["Failure_Date"].fillna(df["Maintenance_Date"])
    df["Outlier_Flag"] = flag_outliers(df, "Maintenance_Cost") | flag_outliers(df, "Downtime_Hours")
    note("Outliers", df["Outlier_Flag"].sum(), "Flagged and retained")
    note("Records after cleaning", len(df), "Saved")

    df = df.sort_values("Work_Order_ID")
    df.to_csv(CLEAN_CSV, index=False, date_format="%Y-%m-%d")
    pd.DataFrame(log).to_csv(QUALITY_CSV, index=False)
    return df, pd.DataFrame(log)
