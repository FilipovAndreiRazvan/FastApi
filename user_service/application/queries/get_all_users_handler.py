from sqlalchemy.orm import Session
from ...application.queries.get_all_users_query import GetAllUsersQuery
from ...domain.repositories.IUserRepository import IUserRepository

class GetAllUsersHandler:
  def __init__(self,db :Session,user_repo : IUserRepository):
    self.db = db
    self.user_repo = user_repo

  def handle(self,query : GetAllUsersQuery):
    return self.user_repo.get_all(self.db)