from ...domain.repositories.ITaskRepository import ITaskRepository
from ...application.queries.get_task_by_user_query import GetTasksByUserQuery
from sqlalchemy.orm import Session

class GetTasksByUserHandler:
    def __init__(self,db : Session, task_repo: ITaskRepository):
        self.task_repo = task_repo
        self.db = db

    def handle(self, query: GetTasksByUserQuery):
        return self.task_repo.get_by_user_id(self.db,query.user_id)
