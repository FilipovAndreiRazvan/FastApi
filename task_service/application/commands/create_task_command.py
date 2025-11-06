from ...interface.schemas.task_schema import CreateTaskSimple

class CreateTaskCommand:
  def __init__(self,task : CreateTaskSimple):
    self.nume = task.nume
    self.descriere = task.descriere
    self.muncitor_id = task.muncitor_id
    self.deadline = task.deadline
    self.project_id = task.project_id