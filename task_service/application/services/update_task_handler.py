from sqlalchemy.orm import Session
from ...domain.repositories.ITaskRepository import ITaskRepository
from ...application.commands.update_task_command import UpdateTaskCommand
from ...interface.schemas.task_schema import UpdateTaskSimple

class UpdateTaskHandler:
  def __init__(self,db :Session,task_repo : ITaskRepository):
    self.db = db
    self.task_repo = task_repo

  def handle(self,command : UpdateTaskCommand):
    task = UpdateTaskSimple(
      nume = command.nume,
      descriere = command.descriere,
      deadline = command.deadline,
      status = command.status,
      project_id = command.project_id,
    )
    self.task_repo.update(self.db,command.task_id,task)