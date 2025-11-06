from ...domain.repositories.IProiectRepository import IProiectRepository
from ...application.commands.update_project_command import UpdateProjectCommand
from ...interface.schemas.project_schema import UpdateProjectSimple
from sqlalchemy.orm import Session

class UpdateProjectHandler:
  def __init__(self,db:Session,project_repo : IProiectRepository):
    self.project_repo = project_repo
    self.db = db

  def handle(self,command : UpdateProjectCommand):
    proiect = UpdateProjectSimple(
          nume=command.nume,
          descriere=command.descriere,
          deadline=command.deadline
        )

    proiect_actualizat = self.project_repo.update(self.db,command.project_db_id,proiect)
    
    return proiect_actualizat