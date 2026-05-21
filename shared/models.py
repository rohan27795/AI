"""Shared database models."""
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Candidate(Base):
    __tablename__ = "candidates"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String)
    resume_text = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Interview(Base):
    __tablename__ = "interviews"
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer)
    job_id = Column(Integer)
    status = Column(String)
    score = Column(Float)
    ats_score = Column(Float)
    fraud_detected = Column(Boolean)
    recommendation = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)