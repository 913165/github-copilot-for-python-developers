import sqlite3
from pathlib import Path

from mcp.server import MCPServer

mcp = MCPServer("lunch")


def connect_database() -> sqlite3.Connection:
    database_path = Path(__file__).resolve().parent / "lunch.db"
    return sqlite3.connect(f"file:{database_path}?mode=ro", uri=True)


@mcp.tool()
def orders_of_day(day: str) -> list[dict[str, str | int]]:
    """Return all lunch orders created on the given day."""
    with connect_database() as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT id, name, dish, created FROM lunchorder "
            "WHERE date(created) = ?",
            (day,),
        ).fetchall()
    return [dict(row) for row in rows]


@mcp.tool()
def count_dish(dish: str) -> int:
    """Return the number of times the given dish was ordered."""
    with connect_database() as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM lunchorder WHERE dish = ?",
            (dish,),
        ).fetchone()
    return int(count[0])


if __name__ == "__main__":
    mcp.run()
