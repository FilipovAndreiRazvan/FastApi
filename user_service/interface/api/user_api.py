from fastapi import APIRouter,Depends,status
from typing import List
from ...infrastructure.database import database
from ...infrastructure.repositories.user_repository import UserRepository
from ...interface.schemas.user_schema import ShowUserSimple,CreateUserSimple,UpdateUserSimple
from sqlalchemy.orm import Session
from ...application.queries import get_all_users_query,get_all_users_handler,get_user_by_id_query,get_user_by_id_handler
from ...application.commands import create_user_command,update_user_command,delete_user_command
from ...application.services import create_user_handler,update_user_handler,delete_user_handler

router = APIRouter(
  prefix = "/user",
  tags = ["users"]
)

repo = UserRepository()

@router.get("",response_model = List[ShowUserSimple])
def all(db : Session = Depends(database.get_db)):
  query = get_all_users_query.GetAllUsersQuery()
  handler = get_all_users_handler.GetAllUsersHandler(db,repo)
  return handler.handle(query)

@router.get("/{id}",response_model = ShowUserSimple)
def get(id : int,db : Session = Depends(database.get_db)):
  query = get_user_by_id_query.GetUserByIdQuery(id)
  handler = get_user_by_id_handler.GetUserByIdHandler(db,repo)
  return handler.handle(query)

@router.post("",status_code = status.HTTP_201_CREATED)
def create(request : CreateUserSimple,db : Session = Depends(database.get_db)):
  command = create_user_command.CreateUserCommand(request)
  handler = create_user_handler.CreateUserHandler(db,repo)
  return handler.handle(command)

@router.delete("/{id}",status_code = status.HTTP_204_NO_CONTENT)
def destroy(id:int,db : Session = Depends(database.get_db)):
  command = delete_user_command.DeleteUserCommand(id)
  handler = delete_user_handler.DeleteUserHandler(db,repo)
  return handler.handle(command)

@router.put("/{id}",status_code=status.HTTP_202_ACCEPTED)
def update(id:int,request : UpdateUserSimple,db : Session = Depends(database.get_db)):
  command = update_user_command.UpdateUserCommand(id,request)
  handler = update_user_handler.UpdateUserHandler(db,repo)
  return handler.handle(command)