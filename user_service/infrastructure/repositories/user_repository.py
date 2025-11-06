from ...infrastructure.database.models import User
from ...interface.schemas.user_schema import ShowUserSimple,CreateUserSimple,UpdateUserSimple
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from ...domain.repositories.IUserRepository import IUserRepository
from typing import List

class UserRepository(IUserRepository):
    
    def get_by_id(self, db: Session, user_id: int) -> ShowUserSimple:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        return user

    def create(self, db: Session, user: CreateUserSimple) -> User:
        new_user = User(
            nume=user.nume,
            prenume=user.prenume,
            functie=user.functie
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return user

    def delete(self, db: Session, user_id: int) -> None:
        user = db.query(User).filter(User.id == user_id)
        if not user.first():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        user.delete(synchronize_session=False)
        db.commit()
        return f"User with id {user_id} deleted"
    
    def update(self,id : int,db : Session,request : UpdateUserSimple):
        user = db.query(User).filter(User.id == id)
        if not user.first():
             raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {id} not found"
            )
        user.update(request.dict())
        db.commit()
        return f"User with id {id} updated"

    def get_all(self, db: Session) -> List[ShowUserSimple]:
        
        return db.query(User).all()
