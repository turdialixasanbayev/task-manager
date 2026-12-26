from datetime import date

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class ProfileUpdate(BaseModel):
    full_name: str | None = Field(
        default=None,
        max_length=100,
    )
    bio: str | None = Field(
        default=None,
        max_length=500,
    )
    birth_date: date | None = None


class ProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    full_name: str | None
    bio: str | None
    birth_date: date | None
