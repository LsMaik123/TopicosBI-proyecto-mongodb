import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGODB_NAME", "biblioteca27")

#Conexión con MongoDB Atlas
#MONGO_URI = os.getenv("MONGODB_URI_ATLAS")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[DB_NAME]

if __name__ == "__main__":
    client.admin.command("ping")
    print(f"Conectado a MongoDB -> BD: {DB_NAME}")
    print("Colecciones existentes:", db.list_collection_names())
