from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.database import Base


if TYPE_CHECKING:
    from app.models import Profile
    from app.models import Task


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    email: Mapped[str] = mapped_column(
        String(256), 
        unique=True,
        nullable=False,
    )

    hashed_password: Mapped[str] = mapped_column(
        String(256),
        nullable=False,
    )

    profile: Mapped[Profile] = relationship(
        back_populates="user",
        uselist=False,
    )

    tasks: Mapped[list[Task]] = relationship(back_populates="owner")
