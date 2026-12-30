from rich.console import Console
from rich.panel import Panel

console = Console()
console.print(Panel("Coffee and cake for 7", title="Today"))
console.print("Open until 18:00", style="green")
