import streamlit as st
from modules import visualizations as v

c = st.session_state.ctx
view = c["view"]
left, right = st.columns(2)
with left:
    v.donut(view.groupby("Maintenance_Type", as_index=False).size(), "Maintenance_Type", "size",
            "Preventive and corrective work orders")
    v.bar(view.groupby("Department", as_index=False)["Maintenance_Cost"].sum(),
          "Department", "Maintenance_Cost", "Cost by department (INR)")
with right:
    v.line(view.groupby("Month", as_index=False)["Maintenance_Cost"].sum(),
           "Month", "Maintenance_Cost", "Monthly cost (INR)")
    v.line(view.groupby("Month", as_index=False).size(), "Month", "size", "Monthly work orders")
st.subheader("Cost and frequency by equipment")
st.dataframe(c["selected"][["Equipment_Name", "Department", "Work_Orders", "Cost"]]
             .sort_values("Cost", ascending=False), hide_index=True, width="stretch")
