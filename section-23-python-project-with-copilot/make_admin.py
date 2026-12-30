import sys

from sqlmodel import Session, select

from shed.db import engine
from shed.models import Member


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python make_admin.py EMAIL")
        sys.exit(1)

    email = sys.argv[1]

    with Session(engine) as session:
        member = session.exec(select(Member).where(Member.email == email)).first()
        if member is None:
            print(f"No member found with email: {email}")
            sys.exit(1)

        member.is_admin = True
        session.add(member)
        session.commit()
        print(f"{member.name} is now an admin.")


if __name__ == "__main__":
    main()
