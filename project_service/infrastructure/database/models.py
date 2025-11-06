from .database import Base
from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.orm import relationship

class Project(Base):
  __tablename__ = "projects"
  id = Column(Integer,primary_key = True,index = True)
  nume = Column(String)
  descriere = Column(String)
  deadline = Column(DateTime)
