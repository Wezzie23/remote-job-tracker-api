from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from . import schemas, crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Remote Job Tracker API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Remote Job Tracker API is running"}

@app.post("/jobs", response_model=schemas.JobResponse)
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db)):
    saved_job, _ = crud.create_job(db=db, job=job)
    return saved_job

@app.get("/jobs", response_model=list[schemas.JobResponse])
def read_jobs(
    location: str | None = Query(default=None),
    title: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    if location:
        return crud.get_jobs_by_location(db, location)
    if title:
        return crud.get_jobs_by_title(db, title)
    return crud.get_jobs(db)