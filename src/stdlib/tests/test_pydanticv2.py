from src.stdlib.pydanticv2.models import UserCreate
import pytest
def test_user_create() -> None:
    user = UserCreate(username='alice', email='1120996904@qq.com', password='12312312ssa')

def test_user_create_invalid() -> None:
    # match 支持正则表达式，精确校验异常类型与报错文案
    with pytest.raises(ValueError, match='不能为负数'):
        user2=UserCreate(username='alice', email='1120996904@qq.com', password='112312')
