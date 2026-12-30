from datetime import date

from sqlmodel import Session, select

from shed.db import engine
from shed.models import Member, Tool
from shed.services import ShedError, borrow_tool, return_tool


def main() -> None:
    with Session(engine) as session:
        noah = session.exec(select(Member).where(Member.name == "Noah")).one()
        olivia = session.exec(select(Member).where(Member.name == "Olivia")).one()
        drill = session.exec(select(Tool).where(Tool.name == "Drill")).one()

        assert noah.id is not None
        assert olivia.id is not None
        assert drill.id is not None

        today = date.today()

        borrow_tool(session, noah.id, drill.id, today)
        print("Noah borrowed the Drill.")

        try:
            borrow_tool(session, olivia.id, drill.id, today)
        except ShedError as error:
            print(f"Olivia could not borrow the Drill: {error}")
        else:
            raise RuntimeError("Olivia borrowed a tool that was already lent.")

        return_tool(session, noah.id, drill.id, today)
        print("Noah returned the Drill.")

        borrow_tool(session, olivia.id, drill.id, today)
        print("Olivia borrowed the Drill.")


if __name__ == "__main__":
    main()
