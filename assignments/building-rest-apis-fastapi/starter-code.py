from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI(title="Task API")

tasks = [
    {"id": 1, "title": "Learn FastAPI", "completed": False},
    {"id": 2, "title": "Build an API", "completed": False},
]


class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    completed: bool = False


@app.get("/")
def read_root():
    return {"message": "Welcome to the Task API"}
