from __future__ import annotations

from uuid import uuid4

from sqlalchemy import ForeignKey, JSON, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class CompanyDB(Base):
    __tablename__ = "companies"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    type: Mapped[str] = mapped_column(String(100), nullable=False)
    known_facts: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)

    people: Mapped[list["PersonDB"]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )


class PersonDB(Base):
    __tablename__ = "people"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(255), nullable=False)
    company_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("companies.id"),
        nullable=False,
    )
    traits: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    likely_objections: Mapped[list[str]] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )
    success_condition: Mapped[str] = mapped_column(String(500), nullable=False)

    company: Mapped[CompanyDB] = relationship(back_populates="people")
