import unittest
from db import SessionLocal
from models import Client, Trainer, Gym


class TestCRUD(unittest.TestCase):

    def setUp(self):
        self.db = SessionLocal()

    def tearDown(self):
        self.db.close()

    def test_create_client(self):
        client = Client(name="Test Client", phone="123", email="test@mail.com")
        self.db.add(client)
        self.db.commit()

        self.assertIsNotNone(client.id)

    def test_create_gym_and_trainer(self):
        gym = Gym(name="Best Gym", address="Center")
        self.db.add(gym)
        self.db.commit()

        trainer = Trainer(name="John", specialization="Fitness", gym_id=gym.id)
        self.db.add(trainer)
        self.db.commit()

        self.assertEqual(trainer.gym_id, gym.id)

    def test_read_clients(self):
        clients = self.db.query(Client).all()
        self.assertIsInstance(clients, list)

    def test_update_client(self):
        client = self.db.query(Client).first()
        if client:
            client.name = "Updated Name"
            self.db.commit()

            updated = self.db.query(Client).first()
            self.assertEqual(updated.name, "Updated Name")

    def test_delete_client(self):
        client = self.db.query(Client).first()
        if client:
            client_id = client.id
            self.db.delete(client)
            self.db.commit()

            deleted = self.db.query(Client).filter_by(id=client_id).first()
            self.assertIsNone(deleted)


if __name__ == "__main__":
    unittest.main()