"""Entry point: global filters and navigation. Run with: streamlit run app.py"""
import streamlit as st
from config import DB_PATH, ROOT, START, END, NOTICE
from modules import sql_queries as q
from modules.kpi_calculations import unit_table, fleet

st.set_page_config(page_title="Equipment Maintenance Analytics", layout="wide")
if not DB_PATH.exists():
    st.error("Database not found. Run: python build_data.py")
    st.stop()
st.markdown(f"<style>{(ROOT / 'assets' / 'style.css').read_text()}</style>", unsafe_allow_html=True)

pages = [st.Page(f"pages/{name}.py", title=name[2:].replace("_", " "), default=name.startswith("1"))
         for name in ["1_Executive_Overview", "2_Equipment_Performance", "3_Failure_Analysis",
                      "4_Maintenance_Analytics", "5_Downtime_Analysis", "6_Data_Quality_Reports"]]
page = st.navigation(pages)


def choose(label, column, table="equipment"):
    options = q.read(f"SELECT DISTINCT {column} FROM {table} ORDER BY 1")[column].tolist()
    return st.sidebar.multiselect(label, options, default=options, key=column)


dates = st.sidebar.date_input("Date range", (START, END), min_value=START, max_value=END)
types = choose("Equipment type", "Equipment_Type")
departments = choose("Department", "Department")
statuses = choose("Equipment status", "Equipment_Status")
maintenance = choose("Maintenance type", "Maintenance_Type", "maintenance_events")
st.sidebar.caption(NOTICE)

if len(dates) != 2 or not (types and departments and statuses and maintenance):
    st.info("Choose a start and end date and at least one value in every filter.")
    st.stop()
start, end = dates
units = q.units(types, departments, statuses)
every = q.events(start, end)
every = every[every["Equipment_ID"].isin(units["Equipment_ID"])]
view = every[every["Maintenance_Type"].isin(maintenance)]
if units.empty or view.empty:
    st.warning("No records match these filters. Widen the selection.")
    st.stop()

table = unit_table(units, every, start, end)        # reliability: all events
selected = unit_table(units, view, start, end)      # cost, frequency, downtime
kpi = fleet(table, every)
kpi.update(Cost=view["Maintenance_Cost"].sum(), Downtime=view["Downtime_Hours"].sum())
st.session_state.ctx = dict(every=every, view=view, table=table, selected=selected,
                            kpi=kpi, start=start, end=end)
st.title(page.title)
if len(maintenance) == 1:
    st.caption("MTBF, MTTR, availability, failures and preventive ratio use both maintenance types.")
page.run()
