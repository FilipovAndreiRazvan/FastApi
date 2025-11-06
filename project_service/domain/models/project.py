from typing import List,Dict
from datetime import datetime

class Proiect:
  def __init__(self,nume:str,descriere:str,muncitori:List[Dict],deadline:datetime):
    self.nume = nume
    self.descriere = descriere
    self.muncitori = muncitori
    self.deadline = deadline
