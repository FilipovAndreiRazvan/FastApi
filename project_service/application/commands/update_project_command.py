from ...interface.schemas.project_schema import UpdateProjectSimple

class UpdateProjectCommand:
  def __init__(self,project_db_id : int,project : UpdateProjectSimple):
    self.project_db_id = project_db_id
    self.nume = project.nume
    self.descriere = project.descriere
    self.deadline = project.deadline
