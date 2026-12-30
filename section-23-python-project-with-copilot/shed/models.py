from datetime import date

from sqlmodel import Field, SQLModel


class Member(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    password_hash: str
    is_admin: bool = Field(default=False)


class Tool(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    description: str
    owner_id: int = Field(foreign_key="member.id", index=True)


class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tool_id: int = Field(foreign_key="tool.id", index=True)
    member_id: int = Field(foreign_key="member.id", index=True)
    borrowed_on: date
    due_on: date
    returned_on: date | None = None


class ToolCreate(SQLModel):
    name: str
    description: str


class ToolPublic(SQLModel):
    id: int
    name: str
    description: str
    is_free: bool


class MemberCreate(SQLModel):
    name: str
    email: str
    password: str


class MemberPublic(SQLModel):
    id: int
    name: str


class Token(SQLModel):
    access_token: str
    token_type: str
