from typing import List, Optional
from sqlalchemy import String, Text, Boolean, DateTime, Enum, ForeignKey, Integer, Float, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class Habit(Base):

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    icon: Mapped[Optional[str]] = mapped_column(String(50))  # Emoji или название иконки
    color: Mapped[str] = mapped_column(String(7), default="#3B82F6")  # HEX цвет

    def __repr__(self) -> str:
        return f"Habit(id={self.id}, title={self.title})"