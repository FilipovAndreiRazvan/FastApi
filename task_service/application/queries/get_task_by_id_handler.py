from sqlalchemy.orm import Session
from ...domain.repositories.ITaskRepository import ITaskRepository
from ...application.queries.get_task_by_id_query import GetTaskByIdQuery

class GetTaskByIdHandler:
  def __init__(self,db : Session,task_repo : ITaskRepository):
    self.db = db
    self.task_repo = task_repo

  def handle(self,query : GetTaskByIdQuery):
    return self.task_repo.get_by_id(self.db,query.id)