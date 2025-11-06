from ...domain.repositories.IProiectRepository import IProiectRepository
from ...infrastructure.database.models import Project
from sqlalchemy.orm import Session
from typing import List
from ...infrastructure.database import database
from ...interface.schemas.project_schema import ShowProjectSimple,CreateProjectSimple,UpdateProjectSimple
from fastapi import HTTPException,status

class ProjectRepository(IProiectRepository):

  def get_by_id(self, db: Session, user_id: int) -> ShowProjectSimple:
    project = db.query(Project).filter(Project.id == user_id).first()
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project with id {user_id} not found"
        )
    return project
        
  def create(self,db : Session,project : CreateProjectSimple) ->Project:
    new_project = Project(
       nume = project.nume,
       descriere = project.descriere,
       deadline = project.deadline
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)   
    return project
    
  def update(self, db: Session, id: int, project : UpdateProjectSimple):
    project_exist = db.query(Project).filter(Project.id == id).first()
    if not project_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project with id {id} not found"
        )
    for key, value in project.dict().items():
        setattr(project_exist, key, value)

    db.commit()
    db.refresh(project_exist)
    return f"Project with id {id} updated"

  def destroy(self, db: Session, project_id: int) -> None:
    project = db.query(Project).filter(Project.id == project_id)
    if not project.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project with id {project_id} not found"
        )
    project.delete(synchronize_session=False)
    db.commit()

  def get_all(self,db : Session) -> List[ShowProjectSimple]:
    return db.query(Project).all()
    