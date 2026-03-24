from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import Response
from starlette import status

from blog import models
from blog.database import get_db
from blog.hashing import Hash
from blog.schemas import ShowUser, User



def create(request:User,db: Session):
    new_user = models.User(name = request.name,email = request.email,password = Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def get_user(id:int, db : Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User id {id} not found")
    return user