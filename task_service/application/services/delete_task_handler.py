from sqlalchemy.orm import Session
from ...domain.repositories.ITaskRepository import ITaskRepository
from ...application.commands.delete_task_command import DeleteTaskCommand

class DeleteTaskHandler:
  def __init__(self,db:Session,task_repo : ITaskRepository):
    self.db = db
    self.task_repo = task_repo

  def handle(self,command : DeleteTaskCommand):
    return self.task_repo.destroy(self.db,command.id)