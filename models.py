from peewee import Model, AutoField, CharField, TextField, DateTimeField
from datetime import datetime
from database import db

class BaseModel(Model):
    class Meta:
        database = db

class Task(BaseModel):
    task_id = AutoField()
    title = CharField()
    description = TextField()
    status = CharField(default="in_progress")  
    created_at = DateTimeField(default=datetime.now)

# Create the table
db.connect()
db.create_tables([Task])
