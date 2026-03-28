from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from db import SessionLocal, engine, Base
import models
import schemas

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def model_to_dict(model, exclude_unset=False):
    if hasattr(model, "model_dump"):
        return model.model_dump(exclude_unset=exclude_unset)
    return model.dict(exclude_unset=exclude_unset)


@app.get("/health")
def health():
    return {"status": "ok"}


# =========================
# CLIENT CRUD
# =========================

@app.get("/clients")
def get_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).all()


@app.post("/clients")
def create_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    new_client = models.Client(**model_to_dict(client))
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    return new_client


@app.put("/clients/{client_id}")
def update_client(client_id: int, data: schemas.ClientUpdate, db: Session = Depends(get_db)):
    client = db.get(models.Client, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    update_data = model_to_dict(data, exclude_unset=True)
    for key, value in update_data.items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)
    return client


@app.delete("/clients/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    client = db.get(models.Client, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    try:
        db.delete(client)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Нельзя удалить клиента, пока у него есть абонементы или посещения"
        )

    return {"status": "deleted"}


# =========================
# GYM CRUD
# =========================

@app.get("/gyms")
def get_gyms(db: Session = Depends(get_db)):
    return db.query(models.Gym).all()


@app.post("/gyms")
def create_gym(gym: schemas.GymCreate, db: Session = Depends(get_db)):
    new_gym = models.Gym(**model_to_dict(gym))
    db.add(new_gym)
    db.commit()
    db.refresh(new_gym)
    return new_gym


@app.put("/gyms/{gym_id}")
def update_gym(gym_id: int, data: schemas.GymUpdate, db: Session = Depends(get_db)):
    gym = db.get(models.Gym, gym_id)
    if not gym:
        raise HTTPException(status_code=404, detail="Зал не найден")

    update_data = model_to_dict(data, exclude_unset=True)
    for key, value in update_data.items():
        setattr(gym, key, value)

    db.commit()
    db.refresh(gym)
    return gym


@app.delete("/gyms/{gym_id}")
def delete_gym(gym_id: int, db: Session = Depends(get_db)):
    gym = db.get(models.Gym, gym_id)
    if not gym:
        raise HTTPException(status_code=404, detail="Зал не найден")

    try:
        db.delete(gym)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Нельзя удалить зал, пока к нему привязаны тренеры или абонементы"
        )

    return {"status": "deleted"}


# =========================
# TRAINER CRUD
# =========================

@app.get("/trainers")
def get_trainers(db: Session = Depends(get_db)):
    return db.query(models.Trainer).all()


@app.post("/trainers")
def create_trainer(trainer: schemas.TrainerCreate, db: Session = Depends(get_db)):
    gym = db.get(models.Gym, trainer.gym_id)
    if not gym:
        raise HTTPException(status_code=400, detail="Зал не найден")

    new_trainer = models.Trainer(**model_to_dict(trainer))
    db.add(new_trainer)
    db.commit()
    db.refresh(new_trainer)
    return new_trainer


@app.put("/trainers/{trainer_id}")
def update_trainer(trainer_id: int, data: schemas.TrainerUpdate, db: Session = Depends(get_db)):
    trainer = db.get(models.Trainer, trainer_id)
    if not trainer:
        raise HTTPException(status_code=404, detail="Тренер не найден")

    update_data = model_to_dict(data, exclude_unset=True)

    if "gym_id" in update_data:
        gym = db.get(models.Gym, update_data["gym_id"])
        if not gym:
            raise HTTPException(status_code=400, detail="Зал не найден")

    for key, value in update_data.items():
        setattr(trainer, key, value)

    db.commit()
    db.refresh(trainer)
    return trainer


@app.delete("/trainers/{trainer_id}")
def delete_trainer(trainer_id: int, db: Session = Depends(get_db)):
    trainer = db.get(models.Trainer, trainer_id)
    if not trainer:
        raise HTTPException(status_code=404, detail="Тренер не найден")

    try:
        db.delete(trainer)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Нельзя удалить тренера, пока у него есть связанные тренировки"
        )

    return {"status": "deleted"}


# =========================
# WORKOUT CRUD
# =========================

@app.get("/workouts")
def get_workouts(db: Session = Depends(get_db)):
    return db.query(models.Workout).all()


@app.post("/workouts")
def create_workout(workout: schemas.WorkoutCreate, db: Session = Depends(get_db)):
    trainer = db.get(models.Trainer, workout.trainer_id)
    if not trainer:
        raise HTTPException(status_code=400, detail="Тренер не найден")

    new_workout = models.Workout(**model_to_dict(workout))
    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)
    return new_workout


@app.put("/workouts/{workout_id}")
def update_workout(workout_id: int, data: schemas.WorkoutUpdate, db: Session = Depends(get_db)):
    workout = db.get(models.Workout, workout_id)
    if not workout:
        raise HTTPException(status_code=404, detail="Тренировка не найдена")

    update_data = model_to_dict(data, exclude_unset=True)

    if "trainer_id" in update_data:
        trainer = db.get(models.Trainer, update_data["trainer_id"])
        if not trainer:
            raise HTTPException(status_code=400, detail="Тренер не найден")

    for key, value in update_data.items():
        setattr(workout, key, value)

    db.commit()
    db.refresh(workout)
    return workout


@app.delete("/workouts/{workout_id}")
def delete_workout(workout_id: int, db: Session = Depends(get_db)):
    workout = db.get(models.Workout, workout_id)
    if not workout:
        raise HTTPException(status_code=404, detail="Тренировка не найдена")

    try:
        db.delete(workout)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Нельзя удалить тренировку, пока к ней привязано расписание"
        )

    return {"status": "deleted"}


# =========================
# MEMBERSHIP CRUD
# =========================

@app.get("/memberships")
def get_memberships(db: Session = Depends(get_db)):
    memberships = db.query(models.Membership).all()
    return [
        {
            "id": m.id,
            "client_id": m.client_id,
            "gym_id": m.gym_id,
            "start_date": m.start_date.isoformat() if m.start_date else None,
            "end_date": m.end_date.isoformat() if m.end_date else None,
            "type": m.type,
        }
        for m in memberships
    ]


@app.post("/memberships")
def create_membership(membership: schemas.MembershipCreate, db: Session = Depends(get_db)):
    client = db.get(models.Client, membership.client_id)
    if not client:
        raise HTTPException(status_code=400, detail="Клиент не найден")

    gym = db.get(models.Gym, membership.gym_id)
    if not gym:
        raise HTTPException(status_code=400, detail="Зал не найден")

    new_membership = models.Membership(**model_to_dict(membership))
    db.add(new_membership)
    db.commit()
    db.refresh(new_membership)

    return {
        "id": new_membership.id,
        "client_id": new_membership.client_id,
        "gym_id": new_membership.gym_id,
        "start_date": new_membership.start_date.isoformat() if new_membership.start_date else None,
        "end_date": new_membership.end_date.isoformat() if new_membership.end_date else None,
        "type": new_membership.type,
    }


@app.put("/memberships/{membership_id}")
def update_membership(membership_id: int, data: schemas.MembershipUpdate, db: Session = Depends(get_db)):
    membership = db.get(models.Membership, membership_id)
    if not membership:
        raise HTTPException(status_code=404, detail="Абонемент не найден")

    update_data = model_to_dict(data, exclude_unset=True)

    if "client_id" in update_data:
        client = db.get(models.Client, update_data["client_id"])
        if not client:
            raise HTTPException(status_code=400, detail="Клиент не найден")

    if "gym_id" in update_data:
        gym = db.get(models.Gym, update_data["gym_id"])
        if not gym:
            raise HTTPException(status_code=400, detail="Зал не найден")

    for key, value in update_data.items():
        setattr(membership, key, value)

    db.commit()
    db.refresh(membership)

    return {
        "id": membership.id,
        "client_id": membership.client_id,
        "gym_id": membership.gym_id,
        "start_date": membership.start_date.isoformat() if membership.start_date else None,
        "end_date": membership.end_date.isoformat() if membership.end_date else None,
        "type": membership.type,
    }


@app.delete("/memberships/{membership_id}")
def delete_membership(membership_id: int, db: Session = Depends(get_db)):
    membership = db.get(models.Membership, membership_id)
    if not membership:
        raise HTTPException(status_code=404, detail="Абонемент не найден")

    db.delete(membership)
    db.commit()
    return {"status": "deleted"}