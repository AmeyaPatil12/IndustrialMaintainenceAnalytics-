"""Plain statements computed from the filtered data."""
import pandas as pd


def build(table, events, start, end):
    out = []
    if events.empty:
        return out
    top = table.loc[table["Downtime_Hours"].idxmax()]
    out.append(f"{top.Equipment_Name} has the highest downtime: {top.Downtime_Hours:,.1f} hours.")
    dept = events.groupby("Department")["Maintenance_Cost"].sum()
    out.append(f"{dept.idxmax()} has the highest maintenance expenditure: INR {dept.max():,.0f}.")
    kinds = events["Failure_Type"].value_counts()
    if len(kinds):
        out.append(f"The most frequent failure type is {kinds.index[0]} ({kinds.iloc[0]} failures).")
    if table["Availability"].notna().any():
        low = table.loc[table["Availability"].idxmin()]
        out.append(f"{low.Equipment_Name} has the lowest availability: {low.Availability:.2f}%.")
    mid = pd.Timestamp(start) + (pd.Timestamp(end) - pd.Timestamp(start)) / 2
    date = pd.to_datetime(events["Event_Date"])
    a = events.loc[date <= mid, "Maintenance_Cost"].sum()
    b = events.loc[date > mid, "Maintenance_Cost"].sum()
    if a and (pd.Timestamp(end) - pd.Timestamp(start)).days >= 60:
        out.append(f"Cost in the second half of the period is {abs(b - a) / a:.1%} "
                   f"{'higher' if b >= a else 'lower'} than in the first half.")
    return out
