from ...interface.schemas.user_schema import UpdateUserSimple

class UpdateUserCommand:
  def __init__(self,user_id : int,user : UpdateUserSimple):
    self.user_id = user_id
    self.nume = user.nume
    self.prenume = user.prenume
    self.functie = user.functie