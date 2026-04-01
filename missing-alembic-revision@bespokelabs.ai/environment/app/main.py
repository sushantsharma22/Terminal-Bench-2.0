from __future__ import annotations

from fastapi import FastAPI, HTTPException
from sqlalchemy import select

from app.db import session_scope
from app.models import Job
from app.schemas import JobCreate, JobOut


app = FastAPI(title="Jobs API", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/jobs", response_model=JobOut, status_code=201)
def create_job(req: JobCreate) -> JobOut:
    with session_scope() as session:
        job = Job(name=req.name, payload=req.payload, priority=req.priority)
        session.add(job)
        session.flush()
        session.refresh(job)
        return JobOut.model_validate(job)


@app.get("/jobs/{job_id}", response_model=JobOut)
def get_job(job_id: int) -> JobOut:
    with session_scope() as session:
        job = session.execute(select(Job).where(Job.id == job_id)).scalar_one_or_none()
        if job is None:
            raise HTTPException(status_code=404, detail="job not found")
        return JobOut.model_validate(job)
