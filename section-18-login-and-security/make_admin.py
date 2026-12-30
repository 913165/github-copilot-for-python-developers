from sqlmodel import Session, select

from club.models import User
from db import engine

email = input("Email: ").strip().lower()

with Session(engine) as session:
    user = session.exec(select(User).where(User.email == email)).first()
    if user is None:
        print("There is no user with this email.")
    else:
        user.role = "admin"
        session.add(user)
        session.commit()
        print(f"{user.name} is now an admin.")
