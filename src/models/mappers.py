from __future__ import annotations

from models.db_models import CompanyDB, PersonDB
from models.models import Company, KnownFacts, Person


def known_facts_dict_to_schema(data: dict) -> KnownFacts:
    return KnownFacts(**data)


def known_facts_schema_to_dict(known_facts: KnownFacts) -> dict:
    return known_facts.model_dump()


# -----------------------------
# CompanyDB <-> Company
# -----------------------------
def companydb_to_company(company_db: CompanyDB) -> Company:
    return Company(
        id=company_db.id,
        name=company_db.name,
        type=company_db.type,
        known_facts=known_facts_dict_to_schema(company_db.known_facts),
    )

def company_to_companydb(company: Company) -> CompanyDB:
    return CompanyDB(
        id=str(company.id),
        name=company.name,
        type=company.type,
        known_facts=known_facts_schema_to_dict(company.known_facts),
    )


# -----------------------------
# PersonDB <-> Person
# -----------------------------
def persondb_to_person(person_db: PersonDB) -> Person:
    return Person(
        id=person_db.id,
        name=person_db.name,
        role=person_db.role,
        company_id=person_db.company_id,
        traits=list(person_db.traits or []),
        likely_objections=list(person_db.likely_objections or []),
        success_condition=person_db.success_condition,
    )

def person_to_persondb(person: Person) -> PersonDB:
    return PersonDB(
        id=person.id,
        name=person.name,
        role=person.role,
        company_id=str(person.company_id),
        traits=list(person.traits),
        likely_objections=list(person.likely_objections),
        success_condition=person.success_condition,
    )
