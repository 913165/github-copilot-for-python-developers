from pydantic import EmailStr
from sqlmodel import Field, SQLModel


class UserBase(SQLModel):
    name: str = Field(min_length=2, max_length=60)
    email: EmailStr = Field(max_length=120, unique=True)


class User(UserBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    password_hash: str = Field(max_length=255)
    role: str = Field(default="member", max_length=10)


class UserCreate(UserBase):
    password: str = Field(min_length=10, max_length=128)


class UserPublic(UserBase):
    id: int
    role: str
