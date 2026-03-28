from locust import HttpUser, task, between, tag
import random


class GymUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.get("/health")

        # получаем реальные id
        res = self.client.get("/clients")
        self.client_ids = [c["id"] for c in res.json()] if res.status_code == 200 else [1]

        res = self.client.get("/trainers")
        self.trainer_ids = [t["id"] for t in res.json()] if res.status_code == 200 else [1]

    # ---------- GET ----------

    @tag("get_put")
    @task(3)
    def view_clients(self):
        self.client.get("/clients", name="GET Clients")

    @tag("get_put")
    @task(2)
    def view_trainers(self):
        self.client.get("/trainers", name="GET Trainers")

    @tag("get_put")
    @task(2)
    def view_workouts(self):
        self.client.get("/workouts", name="GET Workouts")

    # ---------- PUT ----------

    @tag("get_put")
    @task(1)
    def update_client(self):
        client_id = random.choice(self.client_ids)

        self.client.put(
            f"/clients/{client_id}",
            json={
                "name": f"Updated {random.randint(1,1000)}"
            },
            name="PUT Client"
        )

    # ---------- POST ----------

    @tag("with_post")
    @task(2)
    def create_client(self):
        self.client.post(
            "/clients",
            json={
                "name": f"Client{random.randint(1000,9999)}",
                "phone": "999999",
                "email": f"user{random.randint(1000,9999)}@mail.com"
            },
            name="POST Client"
        )

    @tag("with_post")
    @task(1)
    def create_workout(self):
        trainer_id = random.choice(self.trainer_ids)

        self.client.post(
            "/workouts",
            json={
                "name": f"Workout {random.randint(1,10000)}",
                "description": "Gym workout",
                "trainer_id": trainer_id
            },
            name="POST Workout"
        )