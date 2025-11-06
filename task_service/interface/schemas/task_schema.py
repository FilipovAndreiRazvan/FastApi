from pydantic import BaseModel
from datetime import datetime
from typing import Dict

class ShowTaskSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime
  status : str
  project : Dict
  muncitor : Dict

  class Config:
    orm_mode = True

class CreateTaskSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime
  project_id : int
  muncitor_id : int

  class Config:
    orm_mode = True

class UpdateTaskSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime
  project_id : int
  status : str

  class Config:
    orm_mode = True