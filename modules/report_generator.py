"""PDF summary built with Matplotlib and Seaborn."""
from io import BytesIO
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from config import NOTICE
from modules.kpi_calculations import fmt


def pdf_report(kpi, table, events, notes, start, end):
    buffer = BytesIO()
    with PdfPages(buffer) as pdf:
        fig = plt.figure(figsize=(8.27, 11.69))
        lines = ["Industrial Equipment Performance and Maintenance Report",
                 f"Period: {start} to {end}", NOTICE, "",
                 f"Equipment units: {kpi['Equipment']}", f"Failures: {kpi['Failures']}",
                 f"Downtime: {fmt(kpi['Downtime'], ' h')}", f"Maintenance cost: INR {kpi['Cost']:,.0f}",
                 f"MTBF: {fmt(kpi['MTBF'], ' h')}", f"MTTR: {fmt(kpi['MTTR'], ' h')}",
                 f"Availability: {fmt(kpi['Availability'], '%', 2)}", "", "Findings"]
        for note in notes:
            lines += textwrap.wrap(note, 80)
        fig.text(0.08, 0.93, "\n".join(lines), va="top", fontsize=11, linespacing=1.8)
        pdf.savefig(fig)
        plt.close(fig)
        fig, axes = plt.subplots(2, 1, figsize=(8.27, 11.69))
        top = table.nlargest(10, "Downtime_Hours")
        sns.barplot(data=top, x="Downtime_Hours", y="Equipment_Name", ax=axes[0], color="#5b8db8")
        axes[0].set_title("Top 10 units by downtime (hours)")
        dept = events.groupby("Department", as_index=False)["Maintenance_Cost"].sum()
        sns.barplot(data=dept, x="Maintenance_Cost", y="Department", ax=axes[1], color="#d9a441")
        axes[1].set_title("Maintenance cost by department (INR)")
        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)
    return buffer.getvalue()
