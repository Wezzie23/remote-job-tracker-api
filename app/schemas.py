from pydantic import BaseModel

class JobBase(BaseModel):
    title: str
    company: str
    location: str
    job_type: str
    url: str

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int

    class Config:
        from_attributes = True