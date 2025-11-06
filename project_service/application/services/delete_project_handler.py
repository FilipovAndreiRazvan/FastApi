from ...domain.repositories.IProiectRepository import IProiectRepository
from ...application.commands.delete_project_command import DeleteProjectCommand
from sqlalchemy.orm import Session

class DeleteProjectHandler:
  def __init__(self,db : Session,proiect_repo:IProiectRepository):
    self.proiect_repo = proiect_repo
    self.db = db

  def handle(self,command : DeleteProjectCommand) -> None:
    id = command.id

    self.proiect_repo.destroy(self.db,id)
