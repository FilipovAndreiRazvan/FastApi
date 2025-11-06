from .database import Base
from sqlalchemy import Column,Integer,String,DateTime

class Task(Base):
  __tablename__ = "tasks"
  id = Column(Integer,primary_key=True,index=True)
  nume = Column(String)
  descriere = Column(String)
  muncitor_id = Column(Integer)
  deadline = Column(DateTime)
  status = Column(String)
  project_id = Column(Integer)
