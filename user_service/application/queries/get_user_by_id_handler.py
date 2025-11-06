from sqlalchemy.orm import Session
from ...domain.repositories.IUserRepository import IUserRepository
from ...application.queries.get_user_by_id_query import GetUserByIdQuery

class GetUserByIdHandler:
  def __init__(self,db : Session,user_repo : IUserRepository):
    self.db = db
    self.user_repo = user_repo

  def handle(self,query : GetUserByIdQuery):
    return self.user_repo.get_by_id(self.db,query.user_id)