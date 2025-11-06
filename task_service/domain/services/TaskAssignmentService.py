from typing import Dict
from models.task import Task

class TaskAssigmentService:
  @staticmethod
  def poate_aloca_task(user:Dict,task:Task):
    return user.functie == "Programator" and task.status == "Nefinalizat"
  
  def aloca_task(user:Dict,task:Task) -> None:
    if not TaskAssigmentService.poate_aloca_task(user,task):
      raise ValueError("Utilizatorul nu poate fi alocat la acest task.")
    task.muncitor = user