import streamlit as st
from modules import visualizations as v, insights
from modules.kpi_calculations import fmt

c = st.session_state.ctx
k, view, every = c["kpi"], c["view"], c["every"]
cards = [("Total equipment", k["Equipment"]), ("Total failures", k["Failures"]),
         ("Downtime hours", fmt(k["Downtime"])), ("Maintenance cost (INR)", fmt(k["Cost"], digits=0)),
         ("MTBF (fleet)", fmt(k["MTBF"], " h")), ("MTTR (fleet)", fmt(k["MTTR"], " h")),
         ("Availability", fmt(k["Availability"], "%", 2)), ("Preventive ratio", fmt(k["PM_Ratio"], "%"))]
for row in (cards[:4], cards[4:]):
    for col, (label, value) in zip(st.columns(4), row):
        col.metric(label, value)

left, right = st.columns(2)
with left:
    status = c["table"].groupby("Equipment_Status", as_index=False).size()
    v.donut(status, "Equipment_Status", "size", "Equipment status")
    monthly = view.groupby("Month", as_index=False)["Downtime_Hours"].sum()
    v.line(monthly, "Month", "Downtime_Hours", "Monthly downtime hours")
with right:
    failures = every[every["Failure_Date"].notna()].groupby("Month", as_index=False).size()
    v.line(failures, "Month", "size", "Monthly failures")
    cost = view.groupby("Month", as_index=False)["Maintenance_Cost"].sum()
    v.line(cost, "Month", "Maintenance_Cost", "Monthly maintenance cost (INR)")

st.subheader("Findings")
for text in insights.build(c["selected"].assign(Availability=c["table"]["Availability"]),
                           view, c["start"], c["end"]):
    st.write("- " + text)
