from db import SessionLocal
from models import Client

db = SessionLocal()

clients = db.query(Client).all()

print("Clients:", clients)

db.close()