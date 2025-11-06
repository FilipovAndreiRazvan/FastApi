from infrastructure.database.models import User,Proiect
from datetime import datetime

class Task:
  def __init__(self,descriere:str,muncitor:User,nume:str,deadline:datetime,proiect:Proiect,status:str = "Nefinalizat"):
    self.descriere = descriere
    self.nume = nume
    self.muncitor = muncitor
    self.deadline = deadline
    self._status = status
    self.proiect = proiect


  @property
  def status(self) -> str:
    return self._status
  
  @status.setter
  def status(self,value:str):
    self._status = value