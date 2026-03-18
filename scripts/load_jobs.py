import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.database import SessionLocal
from app.schemas import JobCreate
from app.crud import create_job

DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "seed_jobs.json")

def load_jobs():
    db = SessionLocal()

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            jobs = json.load(file)

        for job_data in jobs:
            job = JobCreate(**job_data)
            saved_job, created = create_job(db, job)

            if created:
                print(f"Added: {saved_job.title} at {saved_job.company}")
            else:
                print(f"Skipped duplicate: {saved_job.title} at {saved_job.company}")

    except Exception as e:
        print(f"Error loading jobs: {e}")

    finally:
        db.close()

if __name__ == "__main__":
    load_jobs()