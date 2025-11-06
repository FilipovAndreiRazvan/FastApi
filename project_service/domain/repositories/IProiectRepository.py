from ...infrastructure.database.models import Project
from abc import ABC, abstractmethod

class IProiectRepository(ABC):
    @abstractmethod
    def get_by_id(self, proiect_id: int):
        pass

    @abstractmethod
    def update(self, proiect: Project):
        pass

    @abstractmethod
    def destroy(self, proiect_id: int):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def create(self, task: Project):
        pass