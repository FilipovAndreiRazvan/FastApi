from sqlalchemy.orm import Session
from ...domain.repositories import IUserRepository
from ...application.commands.create_user_command import CreateUserCommand
from ...interface.schemas.user_schema import CreateUserSimple

class CreateUserHandler:
  def __init__(self,db :Session,user_repo : IUserRepository):
    self.db = db
    self.user_repo = user_repo

  def handle(self,command : CreateUserCommand):
    user = CreateUserSimple(
      nume = command.nume,
      prenume = command.prenume,
      functie = command.functie
    )
    return self.user_repo.create(self.db,user)