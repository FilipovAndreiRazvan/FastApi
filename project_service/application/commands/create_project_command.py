from datetime import datetime
from ...interface.schemas.project_schema import CreateProjectSimple

class CreateProjectCommand:
  def __init__(self,project : CreateProjectSimple):
    self.nume = project.nume
    self.descriere = project.descriere
    self.deadline = project.deadline