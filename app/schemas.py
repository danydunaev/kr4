from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, Field, conint, constr


class ErrorItem(BaseModel):
    loc: list[str | int]
    msg: str
    type: str


class ErrorResponse(BaseModel):
    error_code: str
    message: str
    errors: list[ErrorItem] = Field(default_factory=list)


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int


class ValidatedUserIn(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class ValidatedUserOut(BaseModel):
    username: str
    age: int
    email: EmailStr
    phone: str | None = None


class ProductIn(BaseModel):
    title: str
    price: float
    count: int
    description: str