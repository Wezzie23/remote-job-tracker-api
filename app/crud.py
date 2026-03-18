from sqlalchemy.orm import Session
from . import models, schemas

def create_job(db: Session, job: schemas.JobCreate):
    existing_job = db.query(models.Job).filter(models.Job.url == job.url).first()
    if existing_job:
        return existing_job, False

    db_job = models.Job(
        title=job.title,
        company=job.company,
        location=job.location,
        job_type=job.job_type,
        url=job.url
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job, True

def get_jobs(db: Session):
    return db.query(models.Job).all()

def get_jobs_by_location(db: Session, location: str):
    return db.query(models.Job).filter(models.Job.location.ilike(f"%{location}%")).all()

def get_jobs_by_title(db: Session, title: str):
    return db.query(models.Job).filter(models.Job.title.ilike(f"%{title}%")).all()