from pydantic import BaseModel, field_validator


class UserCreate(BaseModel):
    username: str
    email: str
    password: int | str

    @field_validator('password', mode='after')
    @classmethod
    def check_password(cls, v: int | str) -> str:
        s = str(v)
        if len(s) <= 8 or s.isdigit():
            raise ValueError('输入的密码格式不正确')
        return s
