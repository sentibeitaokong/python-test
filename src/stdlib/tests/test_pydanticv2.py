import pytest
from pydantic import ValidationError

from src.stdlib.pydanticv2.models import UserCreate


def test_user_create() -> None:
    user = UserCreate(
        username="alice",
        email="alice@example.com",
        password="secret123",
    )
    assert user.username == "alice"
    assert user.email == "alice@example.com"
    assert user.password == "secret123"


def test_user_create2() -> None:
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(
            username="alice",
            email="alice@example.com",
            password="abc",  # 长度不足 8 位且不含数字
        )
    # 进一步确认报错确实来自 password 字段
    errors = exc_info.value.errors()
    assert errors[0]["loc"] == ("password",)
