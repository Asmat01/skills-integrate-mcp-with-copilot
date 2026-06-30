# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Sign up for activities
- Persist activity and student data in MongoDB

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn pymongo pydantic
   ```

2. Configure MongoDB (optional):

   - `MONGO_URL`: MongoDB connection string (default: `mongodb://localhost:27017`)
   - `DB_NAME`: MongoDB database name (default: `mergington`)

3. Run the application:

   ```
   python app.py
   ```

4. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity and persist the student record if needed    |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student from an activity                        |

## Data Model

The application now uses MongoDB to persist activity and student data.

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Email
   - Name (optional)
   - Grade level (optional)

Data is stored in MongoDB and is preserved across server restarts.
