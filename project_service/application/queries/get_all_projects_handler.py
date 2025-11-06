from ...domain.repositories.IProiectRepository import IProiectRepository
from ...application.queries.get_all_projects_query import GetAllProjectsQuery
from sqlalchemy.orm import Session

class GetAllProjectsHandler:
  def __init__(self,db : Session,project_repo : IProiectRepository):
    self.project_repo = project_repo
    self.db = db

  def handle(self,query : GetAllProjectsQuery):
    return self.project_repo.get_all(self.db)