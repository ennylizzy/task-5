from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
from file_handler import load_applications, save_applications

app = FastAPI()

# Job application data model
class JobApplication(BaseModel):
    name: str
    company: str
    position: str
    status: str # e.g., "pending", "interview", "rejected", "hired"

# POST /applications/ - Add a new application
@app.post("/applications/")
def add_application(application: JobApplication):
    try:
        applications = load_applications()
        applications.append(application.dict())
        save_applications(applications)
        return {"message": "Application added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /applications/ - Get all applications
@app.get("/applications/", response_model=List[JobApplication])
def get_applications():
    try:
        return load_applications()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /applications/search?status=pending - Search by status
@app.get("/applications/search", response_model=List[JobApplication])
def search_applications(status: Optional[str] = Query(None)):
    try:
        applications = load_applications()
        if status:
            filtered = [app for app in applications if app["status"].lower() == status.lower()]
            return filtered
        return applications
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

