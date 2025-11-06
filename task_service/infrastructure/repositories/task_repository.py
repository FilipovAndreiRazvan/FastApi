from ...domain.repositories.ITaskRepository import ITaskRepository
from ...infrastructure.database.models import Task
from sqlalchemy.orm import Session
from typing import List
from fastapi import HTTPException,status
from ...interface.schemas.task_schema import ShowTaskSimple,CreateTaskSimple,UpdateTaskSimple
import requests

class TaskRepository(ITaskRepository):

  def create(self,db : Session,task_data : CreateTaskSimple):

    project = requests.get(f"http://project_service:8003/project/{task_data.project_id}")

    if  project.status_code != 200:
      raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Project with id {task_data.project_id} not found"
      )
    
    muncitor = requests.get(f"http://user_service:8002/user/{task_data.muncitor_id}")

    if muncitor.status_code != 200:
      raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id {task_data.muncitor_id} not found"
      )

    new_task = Task(
      nume = task_data.nume,
      descriere = task_data.descriere,
      deadline = task_data.deadline,
      status="Nefinalizat",
      muncitor_id = task_data.muncitor_id,
      project_id = task_data.project_id

    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)   
    return new_task
  
  def destroy(self,db : Session,id : int):
    task = db.query(Task).filter(Task.id == id)
    if not task.first() : 
      raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = f"Task with id {id} not found" 
      )
    task.delete(synchronize_session = False)
    db.commit()
    return f"Task with {id} deleted" 

  def get_by_id(self,db :Session, id: int) -> ShowTaskSimple:
    task = db.query(Task).filter(Task.id == id).first()

    if not task : 
      raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = f"Task with id {id} not found" 
      )
    
    task_out = ShowTaskSimple(
        nume = task.nume,
        descriere = task.descriere,
        deadline = task.deadline,
        status = task.status,
        muncitor = requests.get(f"http://user_service:8002/user/{task.muncitor_id}").json(),
        project = requests.get(f"http://project_service:8003/project/{task.project_id}").json()
      )
  
    return task_out


  def get_all(self,db : Session) -> List[ShowTaskSimple]:
    tasks =  db.query(Task).all()
    
    tasks_out = []

    for task in tasks:
      task_dict = ShowTaskSimple(
        nume = task.nume,
        descriere = task.descriere,
        deadline = task.deadline,
        status = task.status,
        muncitor = requests.get(f"http://user_service:8002/user/{task.muncitor_id}").json(),
        project = requests.get(f"http://project_service:8003/project/{task.project_id}").json()
      )
      tasks_out.append(task_dict)

    return tasks_out

  def get_by_user_id(self,db :Session,user_id:int) -> List[ShowTaskSimple]:
    tasks = db.query(Task).filter(Task.muncitor_id == user_id).all()

    tasks_out = []

    for task in tasks:
      task_dict = ShowTaskSimple(
        nume = task.nume,
        descriere = task.descriere,
        deadline = task.deadline,
        status = task.status,
        muncitor = requests.get(f"http://user_service:8002/user/{task.muncitor_id}").json(),
        project = requests.get(f"http://project_service:8003/project/{task.project_id}").json()
      )
      tasks_out.append(task_dict)

    return tasks_out

  def update(self,db :Session, id : int,request : UpdateTaskSimple):
    task = db.query(Task).filter(Task.id == id).first()
    project = requests.get(f"http://project_service:8003/project/{request.project_id}")

    if not project:
      raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Project with id {request.project_id} not found"
      )

    if not task:
      raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {id} not found"
      )
    for key, value in request.dict().items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return f"Task with id {id} updated"
    