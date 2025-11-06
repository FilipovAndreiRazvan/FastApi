from pydantic import BaseModel

class ShowUserSimple(BaseModel):
  nume : str
  prenume : str
  functie : str

  class Config:
    orm_mode = True 


class CreateUserSimple(BaseModel):
  nume : str
  prenume : str
  functie : str

  class Config:
    orm_mode = True 

class UpdateUserSimple(BaseModel):
  nume : str
  prenume : str
  functie : str

  class Config:
    form_mode = True 

  