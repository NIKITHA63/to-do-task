from pydantic import BaseModel
from typing import Optional
from typing import List
class TaskCreate(BaseModel):
    title: str
    description: str
    status: Optional[str] = "in_progress"

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    
class BulkTasks(BaseModel):
    tasks: List[TaskCreate]