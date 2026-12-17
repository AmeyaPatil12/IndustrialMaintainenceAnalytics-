import streamlit as st
from modules import visualizations as v

c = st.session_state.ctx
view, t = c["view"], c["selected"]
total = view["Downtime_Hours"].sum()
st.metric("Total downtime hours", f"{total:,.1f}")
left, right = st.columns(2)
with left:
    v.bar(t.nlargest(10, "Downtime_Hours"), "Equipment_Name", "Downtime_Hours", "Top 10 units (hours)", True)
with right:
    v.donut(view.groupby("Department", as_index=False)["Downtime_Hours"].sum(),
            "Department", "Downtime_Hours", "Contribution by department")
v.line(view.groupby("Month", as_index=False)["Downtime_Hours"].sum(), "Month", "Downtime_Hours", "Monthly downtime")
share = t.assign(Contribution_Percent=(100 * t["Downtime_Hours"] / total if total else float("nan")))
st.dataframe(share[["Equipment_Name", "Department", "Downtime_Hours", "Contribution_Percent"]]
             .sort_values("Downtime_Hours", ascending=False).round(2), hide_index=True, width="stretch")
