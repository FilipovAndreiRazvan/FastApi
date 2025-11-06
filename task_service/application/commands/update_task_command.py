from ...interface.schemas.task_schema import UpdateTaskSimple

class UpdateTaskCommand:
  def __init__(self,task_id: id,task : UpdateTaskSimple):
    self.task_id = task_id
    self.nume = task.nume
    self.descriere = task.descriere
    self.deadline = task.deadline
    self.status = task.status
    self.project_id = task.project_id