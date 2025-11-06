from sqlalchemy.orm import Session
from ...domain.repositories.IUserRepository import IUserRepository
from ...application.commands.update_user_command import UpdateUserCommand
from ...interface.schemas.user_schema import UpdateUserSimple

class UpdateUserHandler:
  def __init__(self,db : Session,user_repo : IUserRepository):
    self.db = db
    self.user_repo = user_repo

  def handle(self,command : UpdateUserCommand):
    user = UpdateUserSimple(
      nume = command.nume,
      prenume = command.prenume,
      functie = command.functie
    )
    self.user_repo.update(command.user_id,self.db,user)