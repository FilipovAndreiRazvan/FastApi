from sqlalchemy.orm import Session
from ...infrastructure.repositories.task_repository import TaskRepository
from .get_all_tasks_query import GetAllTaskQuery 

class GetAllTasksHandler:
  def __init__(self,db : Session,task_repo : TaskRepository):
    self.db = db
    self.task_repo = task_repo

  def handle(self,query : GetAllTaskQuery):
    return self.task_repo.get_all(self.db)