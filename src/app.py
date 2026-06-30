"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from pathlib import Path
import os
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import EmailStr

from db import get_collection
from models import Activity, Student, sample_activities

app = FastAPI(
    title="Mergington High School API",
    description="API for viewing and signing up for extracurricular activities",
)

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount(
    "/static",
    StaticFiles(directory=os.path.join(current_dir, "static")),
    name="static",
)

activities_collection = get_collection("activities")
students_collection = get_collection("students")


def serialize_activity(activity: dict) -> dict:
    activity = activity.copy()
    activity["id"] = str(activity.pop("_id"))
    return activity


def seed_activities() -> None:
    if activities_collection.count_documents({}) == 0:
        activities_collection.insert_many(
            [activity.dict() for activity in sample_activities]
        )


seed_activities()


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities() -> List[dict]:
    results = activities_collection.find({})
    return [serialize_activity(activity) for activity in results]


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: EmailStr):
    activity = activities_collection.find_one({"name": activity_name})
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")

    if email in activity.get("participants", []):
        raise HTTPException(status_code=400, detail="Student is already signed up")

    if len(activity.get("participants", [])) >= activity["max_participants"]:
        raise HTTPException(status_code=400, detail="Activity is full")

    activities_collection.update_one(
        {"_id": activity["_id"]},
        {"$push": {"participants": email}},
    )

    if not students_collection.find_one({"email": str(email)}):
        students_collection.insert_one(Student(email=email).dict())

    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: EmailStr):
    activity = activities_collection.find_one({"name": activity_name})
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")

    if email not in activity.get("participants", []):
        raise HTTPException(status_code=400, detail="Student is not signed up for this activity")

    activities_collection.update_one(
        {"_id": activity["_id"]},
        {"$pull": {"participants": email}},
    )

    return {"message": f"Unregistered {email} from {activity_name}"}
