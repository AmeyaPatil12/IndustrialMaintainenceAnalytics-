"""Parameterised queries used by the dashboard."""
import pandas as pd
from config import ROOT
from database.database import connect


def read(sql, params=()):
    with connect() as con:
        return pd.read_sql_query(sql, con, params=params)


def units(types, departments, statuses):
    marks = lambda values: ",".join("?" * len(values))
    sql = (f"SELECT * FROM equipment WHERE Equipment_Type IN ({marks(types)}) "
           f"AND Department IN ({marks(departments)}) AND Equipment_Status IN ({marks(statuses)})")
    return read(sql, [*types, *departments, *statuses])


def events(start, end):
    sql = """SELECT m.*, e.Equipment_Name, e.Equipment_Type, e.Department
             FROM maintenance_events m JOIN equipment e ON e.Equipment_ID = m.Equipment_ID
             WHERE m.Event_Date BETWEEN ? AND ? ORDER BY m.Event_Date"""
    df = read(sql, [str(start), str(end)])
    df["Month"] = pd.to_datetime(df["Event_Date"]).dt.to_period("M").dt.to_timestamp()
    return df


def saved_queries():
    """Run every query in analysis_queries.sql, titled by its comment."""
    text = (ROOT / "database" / "analysis_queries.sql").read_text()
    for block in text.split("-- ")[1:]:
        title, sql = block.split("\n", 1)
        yield title, sql.strip(), read(sql.strip().rstrip(";"))
