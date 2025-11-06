from ...infrastructure.database.models import Task
from abc import ABC, abstractmethod

class ITaskRepository(ABC):
    @abstractmethod
    def get_by_id(self, task_id: int):
        pass

    @abstractmethod
    def create(self, task: Task):
        pass

    @abstractmethod
    def destroy(self, task_id: int):
        pass

    @abstractmethod
    def get_all(self):
        pass
    
    @abstractmethod
    def get_by_user_id(user_id:int):
        pass
    
    @abstractmethod
    def update(self,task : Task):
        pass
