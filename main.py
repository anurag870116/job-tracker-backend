from fastapi import FastAPI

from core.database import Base, engine

# Import all models here
from models.user import User
from models.company import Company
from models.job import Job

from routers.auth import router as auth_router
from routers.company import router as company_router
from routers.job import router as job_router

app = FastAPI(
    title="Job Tracker API",
    version="1.0.0"
)

# Create tables (useful during development)
Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(company_router)
app.include_router(job_router)

@app.get("/")
def home():
    return {
        "message": "Job Tracker API Running Successfully"
    }