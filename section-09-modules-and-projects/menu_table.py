from rich.console import Console
from rich.table import Table

table = Table(title="Cafe Menu")
table.add_column("Drink")
table.add_column("Price", justify="right")
table.add_row("Tea", "3")
table.add_row("Coffee", "4")
table.add_row("Hot chocolate", "5")

Console().print(table)
