import streamlit as st
from modules import visualizations as v

c = st.session_state.ctx
failed = c["every"][c["every"]["Failure_Date"].notna()]
if failed.empty:
    st.info("No failures were recorded for this selection.")
    st.stop()
left, right = st.columns(2)
with left:
    v.donut(failed.groupby("Failure_Type", as_index=False).size(), "Failure_Type", "size", "Failure types")
    v.bar(failed.groupby("Department", as_index=False).size(), "Department", "size", "Failures by department")
with right:
    v.line(failed.groupby("Month", as_index=False).size(), "Month", "size", "Monthly failures")
    year = failed.assign(Year=failed["Month"].dt.year.astype(str)).groupby("Year", as_index=False).size()
    v.bar(year, "Year", "size", "Yearly failures")
v.bar(c["table"].nlargest(10, "Failures"), "Equipment_Name", "Failures", "Top 10 failure-prone units", True)
st.subheader("Failure frequency by equipment")
st.dataframe(c["table"][["Equipment_Name", "Equipment_Type", "Failures"]]
             .sort_values("Failures", ascending=False), hide_index=True, width="stretch")
