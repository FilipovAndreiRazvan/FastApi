from pydantic import BaseModel
from datetime import datetime

class ShowProjectSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime

  class Config:
    orm_mode = True

class CreateProjectSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime

  class Config:
    orm_mode = True

class UpdateProjectSimple(BaseModel):
  nume : str
  descriere : str
  deadline : datetime

  class Config:
    orm_mode = True
