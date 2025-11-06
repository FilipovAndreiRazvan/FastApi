from ...interface.schemas.user_schema import CreateUserSimple

class CreateUserCommand:
  def __init__(self,user : CreateUserSimple):
    self.nume = user.nume
    self.prenume = user.prenume
    self.functie = user.functie