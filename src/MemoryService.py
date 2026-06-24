from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from data.mock_companies import MOCK_COMPANIES
from data.mock_people import MOCK_PEOPLE
from models.db_models import Base, CompanyDB, PersonDB










class MemoryService:
    def __init__(self, db_session: Session):
        self.db = db_session

    def get_company(self, company_name):
        return
    
    def get_all_company_names(self):
        return self.db.scalars(select(CompanyDB)).all()
    
    def get_person_in_company(self, person_name: str, company_name: str):
        return


    def get_all_people_in_company(self, company_name: str):
        return self.db.scalars(
            select(PersonDB).where(PersonDB.company_name == company_name)
        ).all()
    


    
