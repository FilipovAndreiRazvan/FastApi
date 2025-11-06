from ...domain.repositories.IProiectRepository import IProiectRepository
from ...application.commands.create_project_command import CreateProjectCommand
from ...interface.schemas.project_schema import CreateProjectSimple

class CreateProjectHandler:
      def __init__(self,db,proiect_repo:IProiectRepository ):
        self.proiect_repo = proiect_repo
        self.db = db

      def handle(self, command: CreateProjectCommand):
        proiect = CreateProjectSimple(
          nume=command.nume,
          descriere=command.descriere,
          deadline=command.deadline
        )

        proiect_nou =   self.proiect_repo.create(self.db,proiect)
        
        return proiect_nou