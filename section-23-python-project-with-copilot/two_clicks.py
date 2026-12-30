from concurrent.futures import ThreadPoolExecutor
from datetime import date
from threading import Barrier

from sqlalchemy import delete, func
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, select

from shed.db import engine
from shed.models import Loan, Member, Tool
from shed.services import ShedError, borrow_tool


def try_borrow(member_id: int, tool_id: int, barrier: Barrier, today: date) -> None:
    with Session(engine) as session:
        try:
            session.connection()
        except SQLAlchemyError:
            barrier.abort()
            raise

        barrier.wait(timeout=30)
        try:
            borrow_tool(session, member_id, tool_id, today)
        except (ShedError, SQLAlchemyError) as error:
            session.rollback()
            print(f"Member {member_id}: {error}")


def main() -> None:
    with Session(engine) as session:
        noah = session.exec(select(Member).where(Member.name == "Noah")).one()
        olivia = session.exec(select(Member).where(Member.name == "Olivia")).one()
        assert noah.id is not None
        assert olivia.id is not None

        member_ids = [noah.id, olivia.id]
        session.execute(
            delete(Loan).where(
                Loan.member_id.in_(member_ids),
                Loan.returned_on.is_(None),
            )
        )

        tool = Tool(name="Drill", description="", owner_id=noah.id)
        session.add(tool)
        session.commit()
        session.refresh(tool)
        assert tool.id is not None
        tool_id = tool.id

    barrier = Barrier(10)
    today = date.today()

    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = [
            pool.submit(try_borrow, member_ids[i % 2], tool_id, barrier, today)
            for i in range(10)
        ]
        for future in futures:
            future.result()

    with Session(engine) as session:
        count = session.exec(
            select(func.count()).select_from(Loan).where(Loan.tool_id == tool_id)
        ).one()
        print(f"Loans for the tool: {count}")


if __name__ == "__main__":
    main()
