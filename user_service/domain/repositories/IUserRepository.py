from ...infrastructure.database.models import User
from abc import ABC, abstractmethod

class IUserRepository(ABC):
    @abstractmethod
    def get_by_id(self, user_id: int):
        pass

    @abstractmethod
    def create(self, user: User):
        pass

    @abstractmethod
    def delete(self, user_id: int):
        pass

    @abstractmethod
    def get_all(self):
        pass
    
    @abstractmethod
    def update(self,user : User):
        pass
