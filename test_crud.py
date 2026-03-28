import unittest
import uuid
from datetime import datetime, date, timedelta

from db import SessionLocal
from models import (
    Client,
    Gym,
    Trainer,
    Workout,
    Membership,
    Schedule,
    Attendance,
    AppUser,
    Role,
    UserRole,
)


class TestCRUD(unittest.TestCase):
    def setUp(self):
        self.db = SessionLocal()
        self.created = {
            "attendance": [],
            "schedule": [],
            "membership": [],
            "workout": [],
            "trainer": [],
            "client": [],
            "user_role": [],
            "role": [],
            "app_user": [],
            "gym": [],
        }

    def tearDown(self):
        # удаляем созданные записи в безопасном порядке
        for obj in self.created["attendance"]:
            self._safe_delete(obj)
        for obj in self.created["schedule"]:
            self._safe_delete(obj)
        for obj in self.created["membership"]:
            self._safe_delete(obj)
        for obj in self.created["workout"]:
            self._safe_delete(obj)
        for obj in self.created["trainer"]:
            self._safe_delete(obj)
        for obj in self.created["user_role"]:
            self._safe_delete(obj)
        for obj in self.created["role"]:
            self._safe_delete(obj)
        for obj in self.created["app_user"]:
            self._safe_delete(obj)
        for obj in self.created["client"]:
            self._safe_delete(obj)
        for obj in self.created["gym"]:
            self._safe_delete(obj)

        self.db.close()

    def _safe_delete(self, obj):
        try:
            merged = self.db.merge(obj)
            self.db.delete(merged)
            self.db.commit()
        except Exception:
            self.db.rollback()

    def _u(self, prefix="x"):
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    # ===== HELPERS =====

    def _create_client(self):
        client = Client(
            name=self._u("client"),
            phone=self._u("phone"),
            email=f"{self._u('mail')}@test.com",
        )
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        self.created["client"].append(client)
        return client

    def _create_gym(self):
        gym = Gym(
            name=self._u("gym"),
            address=self._u("addr"),
        )
        self.db.add(gym)
        self.db.commit()
        self.db.refresh(gym)
        self.created["gym"].append(gym)
        return gym

    def _create_trainer(self, gym_id):
        trainer = Trainer(
            name=self._u("trainer"),
            specialization="Fitness",
            gym_id=gym_id,
        )
        self.db.add(trainer)
        self.db.commit()
        self.db.refresh(trainer)
        self.created["trainer"].append(trainer)
        return trainer

    def _create_workout(self, trainer_id):
        workout = Workout(
            name=self._u("workout"),
            description="Test workout",
            trainer_id=trainer_id,
        )
        self.db.add(workout)
        self.db.commit()
        self.db.refresh(workout)
        self.created["workout"].append(workout)
        return workout

    def _create_membership(self, client_id, gym_id):
        membership = Membership(
            client_id=client_id,
            gym_id=gym_id,
            start_date=date.today(),
            end_date=date.today() + timedelta(days=30),
            type="monthly",
        )
        self.db.add(membership)
        self.db.commit()
        self.db.refresh(membership)
        self.created["membership"].append(membership)
        return membership

    def _create_schedule(self, workout_id):
        schedule = Schedule(
            workout_id=workout_id,
            start_time=datetime.now(),
            end_time=datetime.now() + timedelta(hours=1),
        )
        self.db.add(schedule)
        self.db.commit()
        self.db.refresh(schedule)
        self.created["schedule"].append(schedule)
        return schedule

    def _create_attendance(self, client_id, schedule_id):
        attendance = Attendance(
            client_id=client_id,
            schedule_id=schedule_id,
            visit_time=datetime.now(),
        )
        self.db.add(attendance)
        self.db.commit()
        self.db.refresh(attendance)
        self.created["attendance"].append(attendance)
        return attendance

    def _create_user(self):
        user = AppUser(
            username=self._u("user"),
            password_hash="hash123",
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        self.created["app_user"].append(user)
        return user

    def _create_role(self):
        role = Role(name=self._u("role"))
        self.db.add(role)
        self.db.commit()
        self.db.refresh(role)
        self.created["role"].append(role)
        return role

    # ===== CLIENT TESTS =====

    def test_01_create_client(self):
        client = self._create_client()
        self.assertIsNotNone(client.id)

    def test_02_read_clients(self):
        clients = self.db.query(Client).all()
        self.assertIsInstance(clients, list)

    def test_03_update_client(self):
        client = self._create_client()
        client.name = "Updated Client"
        self.db.commit()
        self.db.refresh(client)

        updated = self.db.query(Client).filter_by(id=client.id).first()
        self.assertEqual(updated.name, "Updated Client")

    def test_04_delete_client_without_links(self):
        client = self._create_client()
        client_id = client.id

        self.db.delete(client)
        self.db.commit()

        deleted = self.db.query(Client).filter_by(id=client_id).first()
        self.assertIsNone(deleted)

    # ===== GYM TESTS =====

    def test_05_create_gym(self):
        gym = self._create_gym()
        self.assertIsNotNone(gym.id)

    def test_06_read_gyms(self):
        gyms = self.db.query(Gym).all()
        self.assertIsInstance(gyms, list)

    def test_07_update_gym(self):
        gym = self._create_gym()
        gym.name = "Updated Gym"
        self.db.commit()
        self.db.refresh(gym)

        updated = self.db.query(Gym).filter_by(id=gym.id).first()
        self.assertEqual(updated.name, "Updated Gym")

    # ===== TRAINER TESTS =====

    def test_08_create_trainer(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        self.assertEqual(trainer.gym_id, gym.id)

    def test_09_read_trainers(self):
        trainers = self.db.query(Trainer).all()
        self.assertIsInstance(trainers, list)

    def test_10_update_trainer(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)

        trainer.specialization = "Crossfit"
        self.db.commit()
        self.db.refresh(trainer)

        updated = self.db.query(Trainer).filter_by(id=trainer.id).first()
        self.assertEqual(updated.specialization, "Crossfit")

    def test_11_delete_trainer_without_workouts(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        trainer_id = trainer.id

        self.db.delete(trainer)
        self.db.commit()

        deleted = self.db.query(Trainer).filter_by(id=trainer_id).first()
        self.assertIsNone(deleted)

    # ===== WORKOUT TESTS =====

    def test_12_create_workout(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        workout = self._create_workout(trainer.id)

        self.assertEqual(workout.trainer_id, trainer.id)

    def test_13_read_workouts(self):
        workouts = self.db.query(Workout).all()
        self.assertIsInstance(workouts, list)

    def test_14_update_workout(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        workout = self._create_workout(trainer.id)

        workout.description = "Updated workout"
        self.db.commit()
        self.db.refresh(workout)

        updated = self.db.query(Workout).filter_by(id=workout.id).first()
        self.assertEqual(updated.description, "Updated workout")

    def test_15_delete_workout_without_schedule(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        workout = self._create_workout(trainer.id)
        workout_id = workout.id

        self.db.delete(workout)
        self.db.commit()

        deleted = self.db.query(Workout).filter_by(id=workout_id).first()
        self.assertIsNone(deleted)

    # ===== MEMBERSHIP TESTS =====

    def test_16_create_membership(self):
        client = self._create_client()
        gym = self._create_gym()
        membership = self._create_membership(client.id, gym.id)

        self.assertEqual(membership.client_id, client.id)
        self.assertEqual(membership.gym_id, gym.id)

    def test_17_update_membership(self):
        client = self._create_client()
        gym = self._create_gym()
        membership = self._create_membership(client.id, gym.id)

        membership.type = "premium"
        self.db.commit()
        self.db.refresh(membership)

        updated = self.db.query(Membership).filter_by(id=membership.id).first()
        self.assertEqual(updated.type, "premium")

    # ===== SCHEDULE + ATTENDANCE TESTS =====

    def test_18_create_schedule(self):
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        workout = self._create_workout(trainer.id)
        schedule = self._create_schedule(workout.id)

        self.assertEqual(schedule.workout_id, workout.id)

    def test_19_create_attendance(self):
        client = self._create_client()
        gym = self._create_gym()
        trainer = self._create_trainer(gym.id)
        workout = self._create_workout(trainer.id)
        schedule = self._create_schedule(workout.id)
        attendance = self._create_attendance(client.id, schedule.id)

        self.assertEqual(attendance.client_id, client.id)
        self.assertEqual(attendance.schedule_id, schedule.id)

    # ===== USER / ROLE TESTS =====

    def test_20_create_user_role(self):
        user = self._create_user()
        role = self._create_role()

        user_role = UserRole(user_id=user.id, role_id=role.id)
        self.db.add(user_role)
        self.db.commit()

        self.created["user_role"].append(user_role)

        found = self.db.query(UserRole).filter_by(user_id=user.id, role_id=role.id).first()
        self.assertIsNotNone(found)


if __name__ == "__main__":
    unittest.main()