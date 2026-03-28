from pydantic import BaseModel
from typing import Optional
from datetime import date


class ClientBase(BaseModel):
    name: str
    phone: str
    email: str


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class GymBase(BaseModel):
    name: str
    address: str


class GymCreate(GymBase):
    pass


class GymUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None


class TrainerBase(BaseModel):
    name: str
    specialization: str
    gym_id: int


class TrainerCreate(TrainerBase):
    pass


class TrainerUpdate(BaseModel):
    name: Optional[str] = None
    specialization: Optional[str] = None
    gym_id: Optional[int] = None


class WorkoutBase(BaseModel):
    name: str
    description: str
    trainer_id: int


class WorkoutCreate(WorkoutBase):
    pass


class WorkoutUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    trainer_id: Optional[int] = None


class MembershipBase(BaseModel):
    client_id: int
    gym_id: int
    start_date: date
    end_date: date
    type: str


class MembershipCreate(MembershipBase):
    pass


class MembershipUpdate(BaseModel):
    client_id: Optional[int] = None
    gym_id: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    type: Optional[str] = None