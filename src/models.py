from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field


class Activity(BaseModel):
    name: str
    description: str
    schedule: str
    max_participants: int
    participants: List[EmailStr] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Student(BaseModel):
    email: EmailStr
    name: Optional[str] = None
    grade: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


sample_activities = [
    Activity(
        name="Chess Club",
        description="Learn strategies and compete in chess tournaments",
        schedule="Fridays, 3:30 PM - 5:00 PM",
        max_participants=12,
    ),
    Activity(
        name="Programming Class",
        description="Learn programming fundamentals and build software projects",
        schedule="Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        max_participants=20,
    ),
    Activity(
        name="Gym Class",
        description="Physical education and sports activities",
        schedule="Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        max_participants=30,
    ),
    Activity(
        name="Soccer Team",
        description="Join the school soccer team and compete in matches",
        schedule="Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        max_participants=22,
    ),
    Activity(
        name="Basketball Team",
        description="Practice and play basketball with the school team",
        schedule="Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        max_participants=15,
    ),
    Activity(
        name="Art Club",
        description="Explore your creativity through painting and drawing",
        schedule="Thursdays, 3:30 PM - 5:00 PM",
        max_participants=15,
    ),
    Activity(
        name="Drama Club",
        description="Act, direct, and produce plays and performances",
        schedule="Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        max_participants=20,
    ),
    Activity(
        name="Math Club",
        description="Solve challenging problems and participate in math competitions",
        schedule="Tuesdays, 3:30 PM - 4:30 PM",
        max_participants=10,
    ),
    Activity(
        name="Debate Team",
        description="Develop public speaking and argumentation skills",
        schedule="Fridays, 4:00 PM - 5:30 PM",
        max_participants=12,
    ),
]
