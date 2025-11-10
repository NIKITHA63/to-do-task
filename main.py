from fastapi import FastAPI, HTTPException
import service
from schemas import TaskCreate, TaskUpdate, BulkTasks

app = FastAPI(title="FastAPI To-Do App")

@app.post("/tasks")
def create_task(task: TaskCreate):
    return service.create_task(task)

@app.get("/tasks")
def get_all_tasks():
    return {"tasks": service.get_all_tasks()}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return service.get_task_by_id(task_id)

@app.patch("/tasks/{task_id}")
def update_task(task_id: int, update_data: TaskUpdate):
    return service.update_task(task_id, update_data)

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    return service.delete_task(task_id)

@app.post("/tasks/bulk")
def create_multiple_tasks(tasks: BulkTasks):
    return service.create_multiple_tasks(tasks)

