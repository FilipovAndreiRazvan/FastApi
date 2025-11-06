from fastapi import APIRouter,Depends,status
from ...infrastructure.repositories.project_repository import ProjectRepository
from ...infrastructure.database import database
from sqlalchemy.orm import Session
from typing import List
from ...interface.schemas.project_schema import ShowProjectSimple,CreateProjectSimple,UpdateProjectSimple
from ...application.commands import create_project_command,delete_project_command,update_project_command
from ...application.services import create_project_handler,update_project_handler,delete_project_handler
from ...application.queries import get_project_by_id_query,get_project_by_id_handler,get_all_projects_query,get_all_projects_handler

router = APIRouter(
  prefix = "/project",
  tags = ["projects"]
)

repo = ProjectRepository()

@router.get("",response_model = List[ShowProjectSimple])
def get_all(db : Session = Depends(database.get_db)):
  query = get_all_projects_query.GetAllProjectsQuery()
  handler = get_all_projects_handler.GetAllProjectsHandler(db,repo)
  return handler.handle(query)

@router.get("/{id}",response_model = ShowProjectSimple)
def get(id : int,db : Session = Depends(database.get_db)):
  query = get_project_by_id_query.GetProjectByIdQuery(id)
  handler = get_project_by_id_handler.GetProjectByIdHandler(db,repo)
  return handler.handle(query)

@router.post("",status_code = status.HTTP_201_CREATED)
def create_project(project: CreateProjectSimple, db: Session = Depends(database.get_db)):
    command = create_project_command.CreateProjectCommand(project)
    handler = create_project_handler.CreateProjectHandler(db,repo)
    return handler.handle(command)

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def destroy(id : int,db : Session = Depends(database.get_db)):
  command = delete_project_command.DeleteProjectCommand(id)
  handler = delete_project_handler.DeleteProjectHandler(db,repo)
  handler.handle(command)

@router.put("/{id}",status_code = status.HTTP_202_ACCEPTED)
def update(id : int ,project : UpdateProjectSimple,db : Session = Depends(database.get_db)):
  command = update_project_command.UpdateProjectCommand(id,project)
  handler = update_project_handler.UpdateProjectHandler(db,repo)
  handler.handle(command)