from sqlalchemy import Column, Integer, String, Text, Date, Boolean, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    phone_number = Column(String, nullable=True)
    profile_pic_url = Column(String, nullable=True)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)
    deleted_at = Column(TIMESTAMP, nullable=True)

    mornings = relationship("Morning", back_populates="user", cascade="all, delete-orphan")
    evenings = relationship("Evening", back_populates="user", cascade="all, delete-orphan")
    skills = relationship("Skill", back_populates="user", cascade="all, delete-orphan")


class Morning(Base):
    __tablename__ = "mornings"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    date = Column(Date, nullable=False)
    confidence_rating = Column(Integer, nullable=True)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    user = relationship("User", back_populates="mornings")
    activities = relationship("MorningActivity", back_populates="morning", cascade="all, delete-orphan")


class MorningActivity(Base):
    __tablename__ = "morning_activities"
    id = Column(Integer, primary_key=True)
    morning_id = Column(Integer, ForeignKey("mornings.id", ondelete="CASCADE"))
    name = Column(String, nullable=False)
    completed = Column(Boolean, default=False)
    is_priority = Column(Boolean, default=False)
    is_habit_to_protect = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    morning = relationship("Morning", back_populates="activities")


class Evening(Base):
    __tablename__ = "evenings"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    date = Column(Date, nullable=False)
    win = Column(Text)
    mistake = Column(Text)
    lesson_learned = Column(Text)
    mood_rating = Column(Integer)
    energy_level = Column(Integer)
    primary_distraction = Column(Text)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    user = relationship("User", back_populates="evenings")


class Skill(Base):
    __tablename__ = "skills"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    name = Column(String, nullable=False)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)
    deleted_at = Column(TIMESTAMP, nullable=True)

    user = relationship("User", back_populates="skills")
    activities = relationship("SkillActivity", back_populates="skill", cascade="all, delete-orphan")


class SkillActivity(Base):
    __tablename__ = "skill_activities"
    id = Column(Integer, primary_key=True)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"))
    date = Column(Date, nullable=True)
    name = Column(String, nullable=False)
    completed = Column(Boolean, default=False)
    is_priority = Column(Boolean, default=False)
    is_habit_to_protect = Column(Boolean, default=False)
    minutes_practiced = Column(Integer, default=0)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    skill = relationship("Skill", back_populates="activities")
