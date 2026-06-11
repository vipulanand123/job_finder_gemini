from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, index=True, nullable=False)
    role = Column(String, index=True, nullable=False)
    location = Column(String)
    jd_text = Column(Text, nullable=False)
    source = Column(String)
    application_url = Column(String)
    date_posted = Column(DateTime, default=datetime.utcnow)

    # Relationships
    scores = relationship("JobScore", back_populates="job")
    applications = relationship("Application", back_populates="job")

class CandidateProfile(Base):
    __tablename__ = "candidate_profile"

    id = Column(Integer, primary_key=True, index=True)
    skills = Column(JSON, nullable=False) # Store as list of strings
    experience = Column(JSON) # Structured experience data
    preferred_roles = Column(JSON)
    preferred_locations = Column(JSON)

class JobScore(Base):
    __tablename__ = "job_scores"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    score = Column(Integer)
    missing_skills = Column(JSON)
    recommendation = Column(String) # e.g., 'Apply', 'Skip'

    job = relationship("Job", back_populates="scores")

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    company = Column(String)
    role = Column(String)
    applied_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="Applied")
    notes = Column(Text)

    job = relationship("Job", back_populates="applications")