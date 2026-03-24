from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import Response
from starlette import status

from blog import models
from blog.database import get_db
from blog.hashing import Hash
from blog.oauth2 import get_current_user
from blog.repository import user
from blog.schemas import ShowUser, User

router = APIRouter(
    prefix="/user",
    tags=["User"],
)
@router.post("",response_model=ShowUser)
def create(request:User,db: Session = Depends(get_db)):
    return user.create(request,db)
@router.get("/{id}",response_model=ShowUser)
def get_user(id:int, db : Session = Depends(get_db)):
    return user.get_user(id,db)