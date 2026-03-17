from sqlalchemy import Column, Integer, String
from .database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    company = Column(String, index=True)
    location = Column(String, index=True)
    job_type = Column(String, index=True)
    url = Column(String, unique=True, index=True)