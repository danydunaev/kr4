from __future__ import annotations

from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import select

from app.db import SessionLocal
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.models import Product
from app.schemas import ErrorItem, ErrorResponse, ProductIn, UserIn, UserOut, ValidatedUserIn, ValidatedUserOut
from app.store import db, demo_resources, next_user_id


app = FastAPI(title="FastAPI Alembic Demo")


def _error_response(status_code: int, error_code: str, message: str, errors: list[ErrorItem] | None = None) -> JSONResponse:
    payload = ErrorResponse(error_code=error_code, message=message, errors=errors or [])
    return JSONResponse(status_code=status_code, content=payload.model_dump())


@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(_: Request, exc: CustomExceptionA) -> JSONResponse:
    return _error_response(exc.status_code, exc.error_code, exc.message)


@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(_: Request, exc: CustomExceptionB) -> JSONResponse:
    return _error_response(exc.status_code, exc.error_code, exc.message)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    errors = [ErrorItem(loc=list(item["loc"]), msg=item["msg"], type=item["type"]) for item in exc.errors()]
    return _error_response(422, "VALIDATION_ERROR", "Validation failed", errors)


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn) -> UserOut:
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return UserOut(id=user_id, **db[user_id])


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int) -> UserOut:
    if user_id not in db:
        _raise_user_not_found()
    return UserOut(id=user_id, **db[user_id])


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int) -> Response:
    if db.pop(user_id, None) is None:
        _raise_user_not_found()
    return Response(status_code=204)


@app.post("/users/validated", response_model=ValidatedUserOut, status_code=201)
def create_validated_user(user: ValidatedUserIn) -> ValidatedUserOut:
    return ValidatedUserOut(username=user.username, age=user.age, email=user.email, phone=user.phone)


@app.get("/errors/condition")
def raise_custom_exception_a(ready: bool = False) -> dict[str, str]:
    if not ready:
        raise CustomExceptionA(
            message="Condition for CustomExceptionA failed",
            status_code=400,
            error_code="CUSTOM_A_CONDITION_FAILED",
        )
    return {"status": "ok"}


@app.get("/errors/resource/{resource_id}")
def raise_custom_exception_b(resource_id: int) -> dict[str, str]:
    if resource_id not in demo_resources:
        raise CustomExceptionB(
            message=f"Resource {resource_id} was not found",
            status_code=404,
            error_code="CUSTOM_B_NOT_FOUND",
        )
    return {"status": "ok", "resource": demo_resources[resource_id]["name"]}


@app.get("/products")
def list_products() -> list[dict[str, object]]:
    with SessionLocal() as session:
        products = session.scalars(select(Product).order_by(Product.id)).all()
        return [
            {
                "id": product.id,
                "title": product.title,
                "price": float(product.price),
                "count": product.count,
                "description": product.description,
            }
            for product in products
        ]


@app.post("/products", status_code=201)
def create_product(product: ProductIn) -> dict[str, object]:
    with SessionLocal() as session:
        product_row = Product(**product.model_dump())
        session.add(product_row)
        session.commit()
        session.refresh(product_row)
        return {
            "id": product_row.id,
            "title": product_row.title,
            "price": float(product_row.price),
            "count": product_row.count,
            "description": product_row.description,
        }


def _raise_user_not_found() -> None:
    raise CustomExceptionB(message="User not found", status_code=404, error_code="USER_NOT_FOUND")