"""Print a sales summary table from a CSV file."""
import csv
import sys

from rich import box
from rich.console import Console
from rich.table import Table

totals = {}
with open(sys.argv[1]) as f:
    for row in csv.DictReader(f):
        amount = int(row["quantity"]) * int(row["unit_price"])
        totals[row["product"]] = totals.get(row["product"], 0) + amount

table = Table(title="Sales by product", box=box.SIMPLE)
table.add_column("Product")
table.add_column("Revenue", justify="right")
for product, revenue in sorted(totals.items(), key=lambda kv: -kv[1]):
    table.add_row(product, f"${revenue:,}")
Console().print(table)
