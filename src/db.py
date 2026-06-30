import os
from typing import Any

from pymongo import MongoClient
from pymongo.collection import Collection

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "mergington")

client = MongoClient(MONGO_URL)
db = client[DB_NAME]


def get_collection(name: str) -> Collection[Any]:
    return db[name]
