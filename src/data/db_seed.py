from __future__ import annotations

from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from data.mock_companies import MOCK_COMPANIES
from data.mock_people import MOCK_PEOPLE
from models.db_models import Base, CompanyDB, PersonDB


DATA_DIR = Path(__file__).resolve().parent
DATABASE_PATH = DATA_DIR / "mock_sales.sqlite3"
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, future=True)


def seed_database() -> None:
    Base.metadata.create_all(engine)

    with SessionLocal() as session:
        _seed_companies(session)
        _seed_people(session)
        session.commit()


def _seed_companies(session: Session) -> None:
    for company in MOCK_COMPANIES:
        existing_company = session.scalar(
            select(CompanyDB).where(CompanyDB.id == company.id)
        )
        if existing_company is None:
            session.add(
                CompanyDB(
                    id=company.id,
                    name=company.name,
                    type=company.type,
                    known_facts=company.known_facts,
                )
            )


def _seed_people(session: Session) -> None:
    for person in MOCK_PEOPLE:
        existing_person = session.scalar(
            select(PersonDB).where(PersonDB.id == person.id)
        )
        if existing_person is None:
            session.add(
                PersonDB(
                    id=person.id,
                    name=person.name,
                    role=person.role,
                    company_id=person.company_id,
                    traits=list(person.traits or []),
                    likely_objections=list(person.likely_objections or []),
                    success_condition=person.success_condition,
                )
            )


if __name__ == "__main__":
    seed_database()
    print(f"Seeded database at {DATABASE_PATH}")
