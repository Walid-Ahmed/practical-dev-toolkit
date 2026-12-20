"""Show the busiest IP addresses in an access log."""
import sys
from collections import Counter

from rich.console import Console
from rich.table import Table

counts = Counter(line.split()[0] for line in open(sys.argv[1]))
table = Table("IP address", "Requests")
for ip, n in counts.most_common(5):
    table.add_row(ip, str(n))
Console().print(table)
