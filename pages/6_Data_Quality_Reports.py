import pandas as pd
import streamlit as st
from config import RAW_CSV, CLEAN_CSV
from modules import sql_queries as q, insights
from modules.report_generator import pdf_report

c = st.session_state.ctx
st.subheader("Data quality summary (whole dataset)")
st.dataframe(q.read("SELECT * FROM data_quality_log"), hide_index=True, width="stretch")
for title, path in [("Raw data preview", RAW_CSV), ("Cleaned data preview", CLEAN_CSV)]:
    st.subheader(title)
    st.dataframe(pd.read_csv(path, nrows=50), hide_index=True, width="stretch")

st.subheader("Downloads")
st.download_button("Download cleaned dataset (CSV)", CLEAN_CSV.read_bytes(), "cleaned_equipment_data.csv")
st.download_button("Download filtered work orders (CSV)", c["view"].to_csv(index=False), "filtered_work_orders.csv")
st.download_button("Download equipment KPIs (CSV)", c["table"].to_csv(index=False), "equipment_kpis.csv")
notes = insights.build(c["selected"].assign(Availability=c["table"]["Availability"]),
                       c["view"], c["start"], c["end"])
st.download_button("Download summary report (PDF)",
                   pdf_report(c["kpi"], c["selected"], c["view"], notes, c["start"], c["end"]),
                   "maintenance_report.pdf", "application/pdf")

st.subheader("SQL analysis (whole dataset)")
for title, sql, result in q.saved_queries():
    with st.expander(title):
        st.code(sql, language="sql")
        st.dataframe(result, hide_index=True, width="stretch")
