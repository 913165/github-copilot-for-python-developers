from sqlmodel import Session, select

from shed.db import engine, make_tables
from shed.models import Member, Tool
from shed.security import hash_password


def main() -> None:
    make_tables()
    password_hash = hash_password("garden-gate-7")

    with Session(engine) as session:
        first_member = session.exec(select(Member)).first()

        if first_member is None:
            emma = Member(
                name="Emma",
                email="emma@example.com",
                password_hash=password_hash,
                is_admin=False,
            )
            noah = Member(
                name="Noah",
                email="noah@example.com",
                password_hash=password_hash,
                is_admin=False,
            )
            olivia = Member(
                name="Olivia",
                email="olivia@example.com",
                password_hash=password_hash,
                is_admin=False,
            )

            session.add(emma)
            session.add(noah)
            session.add(olivia)
            session.commit()

            session.refresh(emma)
            session.refresh(noah)
            session.refresh(olivia)

            session.add(
                Tool(
                    name="Drill",
                    description="18 volts, with two batteries",
                    owner_id=emma.id,
                )
            )
            session.add(
                Tool(
                    name="Ladder",
                    description="3 meters, very light",
                    owner_id=emma.id,
                )
            )
            session.add(
                Tool(
                    name="Lawn mower",
                    description="Electric, please bring your own cable",
                    owner_id=noah.id,
                )
            )
            session.add(
                Tool(
                    name="Pressure washer",
                    description="Not for old wood",
                    owner_id=olivia.id,
                )
            )
            session.commit()

        member_count = len(session.exec(select(Member)).all())
        tool_count = len(session.exec(select(Tool)).all())

        print(f"{member_count} members")
        print(f"{tool_count} tools")


if __name__ == "__main__":
    main()
