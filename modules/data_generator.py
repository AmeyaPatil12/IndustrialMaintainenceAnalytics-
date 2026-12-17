"""Create simulated work orders with deliberate data-quality problems."""
import numpy as np
import pandas as pd
from config import RAW_CSV, START, END

# type: (failures per year, base cost in INR, failure types)
TYPES = {
    "Pump": (5.5, 9000, ["Seal leak", "Bearing wear", "Cavitation"]),
    "Motor": (4.0, 11000, ["Winding fault", "Bearing wear", "Overheating"]),
    "Compressor": (6.0, 18000, ["Valve failure", "Overheating", "Oil leak"]),
    "Generator": (3.0, 30000, ["Winding fault", "Control fault", "Overheating"]),
    "Heat Exchanger": (2.5, 14000, ["Fouling", "Tube leak"]),
    "Cooling Fan": (4.5, 6000, ["Vibration", "Belt failure", "Bearing wear"]),
}
DEPARTMENTS = ["Cooling Water", "Electrical", "Mechanical", "Utilities", "Instrumentation"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]


def generate(n_units=150, seed=42):
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(1, n_units + 1):
        etype = rng.choice(list(TYPES))
        rate, cost, failures = TYPES[etype]
        installed = pd.Timestamp("2010-01-01") + pd.Timedelta(days=int(rng.integers(0, 4700)))
        run = int(rng.choice([12, 16, 20, 24]))
        discipline = rng.uniform(0.7, 1.0)  # share of monthly preventive work actually done
        age = (START - installed).days / 365
        unit = {"Equipment_ID": f"EQ{i:03d}", "Equipment_Name": f"{etype} {i:03d}",
                "Equipment_Type": etype, "Department": rng.choice(DEPARTMENTS),
                "Installation_Date": installed.date().isoformat(), "Daily_Run_Hours": run,
                "Equipment_Status": rng.choice(["Operational", "Under Maintenance", "Out of Service"],
                                               p=[0.88, 0.09, 0.03])}
        events = []
        for month in pd.date_range(START, END, freq="MS"):
            if rng.random() < discipline:
                events.append(("Preventive", month + pd.Timedelta(days=int(rng.integers(0, 28)))))
        # older and poorly maintained units fail more often
        expected = rate * 3 * (1 + 0.04 * age) * (1 + 1.5 * (1 - discipline))
        for offset in rng.integers(0, (END - START).days - 2, rng.poisson(expected)):
            events.append(("Corrective", START + pd.Timedelta(days=int(offset))))
        for kind, date in events:
            fail = kind == "Corrective"
            priority = rng.choice(PRIORITIES, p=[0.2, 0.4, 0.3, 0.1] if fail else [0.6, 0.3, 0.1, 0])
            level = PRIORITIES.index(priority) + 1
            repair = rng.gamma(3, 1.5 * level) if fail else rng.uniform(1, 4)
            down = repair + (rng.gamma(2, 3 * level) if fail else rng.uniform(0, 1))
            done = date + pd.Timedelta(days=int(rng.integers(0, 3)) if fail else 0)
            rows.append({**unit,
                "Operating_Hours": int((date - installed).days * run),
                "Failure_Date": date.date().isoformat() if fail else None,
                "Failure_Type": rng.choice(failures) if fail else None,
                "Repair_Hours": round(repair, 1), "Downtime_Hours": round(down, 1),
                "Maintenance_Type": kind, "Maintenance_Date": done.date().isoformat(),
                "Maintenance_Cost": round(cost * (0.2 + repair / 10) * rng.uniform(0.8, 1.2)),
                "Technician_ID": f"T{rng.integers(1, 31):02d}", "Priority": priority})
    df = pd.DataFrame(rows)
    df.insert(0, "Work_Order_ID", [f"WO{n:05d}" for n in range(1, len(df) + 1)])

    def pick(share):
        return rng.choice(df.index, int(len(df) * share), replace=False)

    for col in ["Technician_ID", "Maintenance_Cost", "Priority", "Department", "Repair_Hours"]:
        df.loc[pick(0.01), col] = np.nan
    df.loc[pick(0.005), "Maintenance_Cost"] *= 8          # outliers
    df.loc[pick(0.003), "Downtime_Hours"] *= -1           # invalid values
    bad = pick(0.02)                                      # inconsistent formats
    df.loc[bad, "Maintenance_Date"] = pd.to_datetime(df.loc[bad, "Maintenance_Date"]).dt.strftime("%d-%m-%Y")
    bad = pick(0.02)
    df.loc[bad, "Equipment_Type"] = " " + df.loc[bad, "Equipment_Type"].str.upper()
    df = pd.concat([df, df.loc[pick(0.02)]]).sample(frac=1, random_state=seed)
    df.to_csv(RAW_CSV, index=False)
    return df
