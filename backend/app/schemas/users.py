from pydantic import BaseModel, Field

class UserBase(BaseModel):
    login: str = Field(
        ...,
        min_length = 4,
        max_length = 12,
        description = "Login name",
    )
    password: str = Field(
        ...,
        min_length = 6,
        max_length = 16,
        description = "Password",
    )

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    pass