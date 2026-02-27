from typing import Optional
from sqlmodel import SQLModel, Field, Column, String

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(sa_column=Column("username", String, unique=True, index=True), max_length=50)
    hashed_password: str