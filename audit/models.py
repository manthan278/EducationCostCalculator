import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID
from db.base import Base

class EducationReport(Base):
    __tablename__ = 'education_reports'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    client_ip = Column(String)
    age = Column(Integer)
    duration = Column(Integer)

    tuition_year1 = Column(Float)
    tuition_year2 = Column(Float)
    tuition_year3 = Column(Float)
    tuition_year4 = Column(Float)
    tuition_total = Column(Float)

    accommodation_year1 = Column(Float)
    accommodation_year2 = Column(Float)
    accommodation_year3 = Column(Float)
    accommodation_year4 = Column(Float)
    accommodation_total = Column(Float)

    food_year1 = Column(Float)
    food_year2 = Column(Float)
    food_year3 = Column(Float)
    food_year4 = Column(Float)
    food_total = Column(Float)

    other_year1 = Column(Float)
    other_year2 = Column(Float)
    other_year3 = Column(Float)
    other_year4 = Column(Float)
    other_total = Column(Float)

    annual_total_year1 = Column(Float)
    annual_total_year2 = Column(Float)
    annual_total_year3 = Column(Float)
    annual_total_year4 = Column(Float)

    years_to_education_year1 = Column(Integer)
    years_to_education_year2 = Column(Integer)
    years_to_education_year3 = Column(Integer)
    years_to_education_year4 = Column(Integer)

    education_years = Column(String)
    overall_total = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
