from fastapi import FastAPI
from pydantic import BaseModel
import openai

app = FastAPI(title="Task Manager with AI")

class Task(BaseModel):
    title: str
    description: str

tasks = []

@app.post("/add_task")
async def add_task(task: Task):
    tasks.append(task.dict())
    return {"message": "Task added", "tasks": tasks}

@app.get("/tasks")
async def get_tasks():
    return {"tasks": tasks}

@app.post("/prioritize")
async def prioritize():
    # Placeholder AI integration
    return {"prioritized": sorted(tasks, key=lambda x: x['title'])}
