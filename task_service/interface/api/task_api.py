from fastapi import APIRouter,Depends,status
from ...infrastructure.repositories import task_repository
from ...infrastructure.database import database
from sqlalchemy.orm import Session
from typing import List
from ...interface.schemas.task_schema import ShowTaskSimple,CreateTaskSimple,UpdateTaskSimple
from ...application.queries import get_all_tasks_query,get_all_tasks_handler,get_task_by_id_query,get_task_by_id_handler,get_task_by_user_query,get_task_by_user_handler
from ...application.commands import create_task_command,delete_task_command,update_task_command
from ...application.services import create_task_handler,delete_task_handler,update_task_handler


router = APIRouter(
  prefix = "/task",
  tags = ["tasks"]
)

task_repo = task_repository.TaskRepository()


@router.get("",response_model = List[ShowTaskSimple])
def get_all(db : Session = Depends(database.get_db)):
  query = get_all_tasks_query.GetAllTaskQuery()
  handler = get_all_tasks_handler.GetAllTasksHandler(db,task_repo)
  return handler.handle(query)

@router.get("/{id}",response_model = ShowTaskSimple)
def get(id : int,db : Session = Depends(database.get_db)):
  query = get_task_by_id_query.GetTaskByIdQuery(id)
  handler = get_task_by_id_handler.GetTaskByIdHandler(db,task_repo)
  return handler.handle(query)

@router.get("/muncitor/{user_id}",response_model = List[ShowTaskSimple])
def get_by_user_id(user_id : int,db : Session = Depends(database.get_db)):
  query = get_task_by_user_query.GetTasksByUserQuery(user_id)
  handler = get_task_by_user_handler.GetTasksByUserHandler(db,task_repo)
  return handler.handle(query)

@router.post("",status_code = status.HTTP_201_CREATED)
def create(request : CreateTaskSimple,db : Session = Depends(database.get_db)):
  command = create_task_command.CreateTaskCommand(request)
  handler = create_task_handler.CreateTaskHandler(db,task_repo)
  return handler.handle(command)

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def destroy(id : int,db : Session = Depends(database.get_db)):
  command = delete_task_command.DeleteTaskCommand(id)
  handler = delete_task_handler.DeleteTaskHandler(db,task_repo)
  return handler.handle(command)

@router.put("/{id}",status_code = status.HTTP_202_ACCEPTED)
def update(id : int ,request : UpdateTaskSimple,db : Session = Depends(database.get_db)):
  command = update_task_command.UpdateTaskCommand(id,request)
  handler = update_task_handler.UpdateTaskHandler(db,task_repo)
  return handler.handle(command)