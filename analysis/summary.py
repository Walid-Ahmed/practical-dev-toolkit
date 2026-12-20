"""Chapter 10: summarize toolkit-lab sales by region (pandas + rich).

Run inside the conda environment:  conda activate analysis && python summary.py
"""
from pathlib import Path

import pandas as pd
from rich.console import Console
from rich.table import Table

csv = Path(__file__).resolve().parent.parent / "toolkit-lab" / "data" / "sales.csv"
df = pd.read_csv(csv)
df["revenue"] = df["quantity"] * df["unit_price"]  # one sale's total
by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

table = Table(title="Revenue by region")
table.add_column("Region")
table.add_column("Revenue", justify="right")
for region, revenue in by_region.items():
    table.add_row(region, f"{revenue:,}")
Console().print(table)
