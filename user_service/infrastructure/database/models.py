from .database import Base
from sqlalchemy import Column,Integer,String,ForeignKey,DateTime,Boolean
from sqlalchemy.orm import relationship

class User(Base):
  __tablename__ = "users"
  id = Column(Integer,primary_key = True,index = True)
  nume = Column(String)
  prenume = Column(String)
  functie = Column(String)
  task = Column(Boolean, default=False) 