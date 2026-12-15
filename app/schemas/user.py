# app/schemas/user.py
from pydantic import BaseModel, Field, field_validator


class UserSignup(BaseModel):
    nickname: str = Field(..., min_length=2, max_length=20)
    password: str = Field(..., min_length=8)

    @field_validator("password")
    @classmethod
    def _check_password_policy(cls, v: str):
        stripped = v.strip()
        if len(stripped) < 8:
            raise ValueError("비밀번호는 8자 이상으로 입력해주세요.")
        if len(stripped.encode("utf-8")) > 72:
            raise ValueError("비밀번호는 72바이트 이하로 입력해주세요.")
        return v


class UserLogin(BaseModel):
    nickname: str
    password: str
