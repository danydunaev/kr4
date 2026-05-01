from __future__ import annotations

import pytest


@pytest.mark.asyncio
async def test_create_user(client, fake) -> None:
    payload = {"username": fake.user_name(), "age": fake.random_int(min=19, max=80)}

    response = await client.post("/users", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["username"] == payload["username"]
    assert data["age"] == payload["age"]


@pytest.mark.asyncio
async def test_get_existing_user(client, fake) -> None:
    create_response = await client.post(
        "/users",
        json={"username": fake.user_name(), "age": fake.random_int(min=19, max=80)},
    )
    user_id = create_response.json()["id"]

    response = await client.get(f"/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["id"] == user_id


@pytest.mark.asyncio
async def test_get_missing_user_returns_custom_error(client) -> None:
    response = await client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["error_code"] == "USER_NOT_FOUND"
    assert response.json()["message"] == "User not found"


@pytest.mark.asyncio
async def test_delete_existing_user(client, fake) -> None:
    create_response = await client.post(
        "/users",
        json={"username": fake.user_name(), "age": fake.random_int(min=19, max=80)},
    )
    user_id = create_response.json()["id"]

    response = await client.delete(f"/users/{user_id}")

    assert response.status_code == 204
    assert response.text == ""


@pytest.mark.asyncio
async def test_delete_user_twice_returns_not_found(client, fake) -> None:
    create_response = await client.post(
        "/users",
        json={"username": fake.user_name(), "age": fake.random_int(min=19, max=80)},
    )
    user_id = create_response.json()["id"]

    first_delete = await client.delete(f"/users/{user_id}")
    second_delete = await client.delete(f"/users/{user_id}")

    assert first_delete.status_code == 204
    assert second_delete.status_code == 404
    assert second_delete.json()["error_code"] == "USER_NOT_FOUND"


@pytest.mark.asyncio
async def test_custom_exception_a_handler(client) -> None:
    response = await client.get("/errors/condition?ready=false")

    assert response.status_code == 400
    body = response.json()
    assert body["error_code"] == "CUSTOM_A_CONDITION_FAILED"
    assert body["message"] == "Condition for CustomExceptionA failed"


@pytest.mark.asyncio
async def test_custom_exception_b_handler(client) -> None:
    response = await client.get("/errors/resource/999")

    assert response.status_code == 404
    body = response.json()
    assert body["error_code"] == "CUSTOM_B_NOT_FOUND"
    assert body["message"] == "Resource 999 was not found"


@pytest.mark.asyncio
async def test_validation_error_handler(client) -> None:
    response = await client.post(
        "/users/validated",
        json={
            "username": "ab",
            "age": 17,
            "email": "invalid-email",
            "password": "short",
            "phone": "1234567890",
        },
    )

    assert response.status_code == 422
    body = response.json()
    assert body["error_code"] == "VALIDATION_ERROR"
    assert body["message"] == "Validation failed"
    assert len(body["errors"]) >= 2


@pytest.mark.asyncio
async def test_validated_user_endpoint_accepts_valid_payload(client, fake) -> None:
    response = await client.post(
        "/users/validated",
        json={
            "username": fake.user_name(),
            "age": 25,
            "email": fake.email(),
            "password": "password1",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["age"] == 25


@pytest.mark.asyncio
async def test_product_create_and_list(client) -> None:
    create_response = await client.post(
        "/products",
        json={"title": "Monitor", "price": 199.99, "count": 3, "description": "27 inch display"},
    )

    assert create_response.status_code == 201

    list_response = await client.get("/products")

    assert list_response.status_code == 200
    assert list_response.json()[0]["title"] == "Monitor"