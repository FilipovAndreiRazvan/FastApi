from sqlalchemy.orm import Session
from ...application.commands.delete_user_command import DeleteUserCommand
from ...domain.repositories.IUserRepository import IUserRepository

class DeleteUserHandler:
  def __init__(self,db : Session,user_repo : IUserRepository):
    self.db = db
    self.user_repo = user_repo

  def handle(self,command : DeleteUserCommand):
    self.user_repo.delete(self.db,command.user_id)