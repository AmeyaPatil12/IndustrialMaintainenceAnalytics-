import streamlit as st
from modules import visualizations as v

t = st.session_state.ctx["table"]
left, right = st.columns(2)
with left:
    v.bar(t.nsmallest(10, "Availability"), "Equipment_Name", "Availability", "Lowest availability (%)", True)
    v.bar(t.nlargest(10, "Failures"), "Equipment_Name", "Failures", "Most failures", True)
with right:
    v.bar(t.nlargest(10, "Downtime_Hours"), "Equipment_Name", "Downtime_Hours", "Most downtime (hours)", True)
    v.bar(t.nlargest(10, "Operating_Hours"), "Equipment_Name", "Operating_Hours", "Most operating hours", True)
kinds = t.groupby("Equipment_Type", as_index=False)[["Availability", "MTBF", "MTTR"]].mean()
st.subheader("Average of unit values by equipment type")
st.dataframe(kinds.round(2), hide_index=True, width="stretch")
st.subheader("Availability ranking and performance")
columns = ["Equipment_Name", "Equipment_Type", "Department", "Equipment_Status", "Operating_Hours",
           "Failures", "Downtime_Hours", "MTBF", "MTTR", "Availability"]
st.dataframe(t.sort_values("Availability", ascending=False)[columns].round(2), hide_index=True, width="stretch")
