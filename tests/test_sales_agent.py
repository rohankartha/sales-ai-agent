# Dependencies
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

import pytest
from agents.SalesAgent import SalesAgent
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy import create_engine, select
from src.MemoryService import MemoryService

from data.db_seed import SessionLocal

# 
# @pytest.fixture
# def agent() -> SalesAgent:
#     return SalesAgent(llm_client=None)


def test_memory():
    print("test")
    with SessionLocal() as session:
        memory = MemoryService(session)

        print(memory.get_all_company_names())
        print(memory.get_all_people_in_company("Acme"))



