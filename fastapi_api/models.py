from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import relationship

from database import Base

from datetime import datetime


class User(Base):

    __tablename__ = "gym_management_user"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))

    email = Column(String(100), unique=True)

    role = Column(String(20), default="MEMBER")

    password_hash = Column(String(255))

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


class StudioBranch(Base):

    __tablename__ = "gym_management_studiobranch"

    id = Column(Integer, primary_key=True)

    branch_name = Column(String(100))

    address = Column(String(255))

    contact_number = Column(String(20))


class FitnessClass(Base):

    __tablename__ = "gym_management_fitnessclass"

    id = Column(Integer, primary_key=True)

    branch_id = Column(
        Integer,
        ForeignKey("gym_management_studiobranch.id")
    )

    class_type = Column(String(50))

    instructor_name = Column(String(100))

    schedule_time = Column(DateTime)

    max_capacity = Column(Integer)

    is_active = Column(
        Boolean,
        default=True
    )


class Reservation(Base):

    __tablename__ = "gym_management_reservation"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("gym_management_user.id")
    )

    fitness_class_id = Column(
        Integer,
        ForeignKey("gym_management_fitnessclass.id")
    )

    status = Column(
        String(20),
        default="ACTIVE"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )