from db import SessionLocal
import models
from datetime import datetime, date
import random

db = SessionLocal()


def seed():
    try:
        gyms = []
        for i in range(5):
            gym = models.Gym(
                name=f"Gym {i}",
                address=f"Street {i}"
            )
            gyms.append(gym)

        db.add_all(gyms)
        db.commit()

        trainers = []
        for i in range(15):
            trainer = models.Trainer(
                name=f"Trainer {i}",
                specialization=random.choice(["Fitness", "Crossfit", "Yoga"]),
                gym_id=random.choice(gyms).id
            )
            trainers.append(trainer)

        db.add_all(trainers)
        db.commit()

        clients = []
        for i in range(50):
            client = models.Client(
                name=f"Client {i}",
                phone=f"10000{i}",
                email=f"client{i}@mail.com"
            )
            clients.append(client)

        db.add_all(clients)
        db.commit()

        workouts = []
        for i in range(30):
            workout = models.Workout(
                name=f"Workout {i}",
                description="Training session",
                trainer_id=random.choice(trainers).id
            )
            workouts.append(workout)

        db.add_all(workouts)
        db.commit()

        schedules = []
        for i in range(30):
            schedule = models.Schedule(
                workout_id=random.choice(workouts).id,
                start_time=datetime(2025, 1, random.randint(1, 28), 10, 0),
                end_time=datetime(2025, 1, random.randint(1, 28), 11, 0)
            )
            schedules.append(schedule)

        db.add_all(schedules)
        db.commit()

        memberships = []
        for client in clients:
            membership = models.Membership(
                client_id=client.id,
                gym_id=random.choice(gyms).id,
                start_date=date(2025, 1, 1),
                end_date=date(2025, 6, 1),
                type=random.choice(["monthly", "premium"])
            )
            memberships.append(membership)

        db.add_all(memberships)
        db.commit()

        for i in range(50):
            attendance = models.Attendance(
                client_id=random.choice(clients).id,
                schedule_id=random.choice(schedules).id,
                visit_time=datetime.now()
            )
            db.add(attendance)

        db.commit()

        print("✅ БД заполнена тестовыми данными!")

    finally:
        db.close()


if __name__ == "__main__":
    seed()