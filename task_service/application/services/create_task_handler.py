from ...application.commands.create_task_command import CreateTaskCommand
from ...domain.repositories import ITaskRepository
from ...interface.schemas.task_schema import CreateTaskSimple
from sqlalchemy.orm import Session
import requests

class CreateTaskHandler:
    def __init__(self,db:Session, task_repo: ITaskRepository):
        self.db = db
        self.task_repo = task_repo

    def handle(self, command: CreateTaskCommand):
        muncitor = requests.get(f"http://user_service:8002/user/{command.muncitor_id}")
        project = requests.get(f"http://project_service:8003/project/{command.project_id}")

        task = CreateTaskSimple(
            nume = command.nume,
            descriere=command.descriere,
            muncitor=muncitor,
            deadline=command.deadline,
            project=project,
            project_id = command.project_id,     
            muncitor_id = command.muncitor_id,
        )

        self.task_repo.create(self.db,task)

        return task
