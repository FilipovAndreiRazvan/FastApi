from ...domain.repositories.IProiectRepository import IProiectRepository
from ...application.queries.get_project_by_id_query import GetProjectByIdQuery
from sqlalchemy.orm import Session

class GetProjectByIdHandler:
  def __init__(self,db:Session,project_repo : IProiectRepository):
    self.project_repo = project_repo
    self.db = db

  def handle(self,query : GetProjectByIdQuery):
    return self.project_repo.get_by_id(self.db,query.id)