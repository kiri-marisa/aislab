from sqlalchemy import Column, Integer, String, ForeignKey, Date, DateTime, Text
from sqlalchemy.orm import relationship
from db import Base


class Gym(Base):
    __tablename__ = "gym"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    address = Column(String(200))

    trainers = relationship("Trainer", back_populates="gym")
    memberships = relationship("Membership", back_populates="gym")


class Trainer(Base):
    __tablename__ = "trainer"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    specialization = Column(String(100))

    gym_id = Column(Integer, ForeignKey("gym.id"))
    gym = relationship("Gym", back_populates="trainers")


class Client(Base):
    __tablename__ = "client"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    phone = Column(String(20))
    email = Column(String(100))

    memberships = relationship("Membership", back_populates="client")


class Workout(Base):
    __tablename__ = "workout"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    description = Column(Text)

    trainer_id = Column(Integer, ForeignKey("trainer.id"))
    trainer = relationship("Trainer")


class Schedule(Base):
    __tablename__ = "schedule"

    id = Column(Integer, primary_key=True)

    workout_id = Column(Integer, ForeignKey("workout.id"))
    start_time = Column(DateTime)
    end_time = Column(DateTime)

    workout = relationship("Workout")


class Membership(Base):
    __tablename__ = "membership"

    id = Column(Integer, primary_key=True)

    client_id = Column(Integer, ForeignKey("client.id"))
    gym_id = Column(Integer, ForeignKey("gym.id"))
    start_date = Column(Date)
    end_date = Column(Date)
    type = Column(String(50))

    client = relationship("Client", back_populates="memberships")
    gym = relationship("Gym", back_populates="memberships")


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True)

    client_id = Column(Integer, ForeignKey("client.id"))
    schedule_id = Column(Integer, ForeignKey("schedule.id"))
    visit_time = Column(DateTime)


class AppUser(Base):
    __tablename__ = "app_user"

    id = Column(Integer, primary_key=True)
    username = Column(String(50))
    password_hash = Column(String(200))


class Role(Base):
    __tablename__ = "role"

    id = Column(Integer, primary_key=True)
    name = Column(String(50))


class UserRole(Base):
    __tablename__ = "user_role"

    user_id = Column(Integer, ForeignKey("app_user.id"), primary_key=True)
    role_id = Column(Integer, ForeignKey("role.id"), primary_key=True)