# rule-service/db_models.py
from sqlalchemy import Column, Integer, String
from database import Base

class RuleORM(Base):
    __tablename__ = "rules"

    id = Column(Integer, primary_key=True, index=True)
    priority = Column(Integer, index=True)
    source_ip = Column(String, index=True)
    destination_ip = Column(String, index=True)
    port = Column(String, index=True)
    protocol = Column(String, index=True)
    action = Column(String, index=True)
    start_time = Column(String, nullable=True)
    end_time = Column(String, nullable=True)
