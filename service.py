from models import Task
from playhouse.shortcuts import model_to_dict
from fastapi import HTTPException

def create_task(task_data):
    task = Task.create(**task_data.dict())
    return model_to_dict(task)

def get_all_tasks():
    return [model_to_dict(t) for t in Task.select()]

def get_task_by_id(task_id: int):
    try:
        return model_to_dict(Task.get(Task.task_id == task_id))
    except Task.DoesNotExist:
        raise HTTPException(status_code=404, detail="Task not found")

def delete_task(task_id: int):
    deleted = Task.delete().where(Task.task_id == task_id).execute()
    if deleted:
        return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")

def update_task(task_id: int, update_data):
    try:
        task = Task.get(Task.task_id == task_id)
        data = update_data.dict(exclude_unset=True)
        for key, value in data.items():
            setattr(task, key, value)
        task.save()
        return model_to_dict(task)
    except Task.DoesNotExist:
        raise HTTPException(status_code=404, detail="Task not found")

def create_multiple_tasks(tasks_data):
    Task.insert_many([t.dict() for t in tasks_data.tasks]).execute()
    return {"message": f"{len(tasks_data.tasks)} tasks created successfully!"}
