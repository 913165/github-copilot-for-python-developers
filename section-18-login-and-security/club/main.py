from fastapi import FastAPI, HTTPException
from sqlmodel import select

from club.login import AdminDep, SessionDep, router
from club.models import User, UserPublic

app = FastAPI(title="Sports Club")
app.include_router(router)


@app.get("/users", response_model=list[UserPublic])
def list_users(admin: AdminDep, session: SessionDep):
    return session.exec(select(User)).all()


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int, admin: AdminDep, session: SessionDep):
    if user_id == admin.id:
        raise HTTPException(status_code=409, detail="You cannot delete yourself")
    user = session.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
