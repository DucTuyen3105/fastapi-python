from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status
from blog import models, oauth2
from blog.database import SessionLocal, get_db
from blog.repository import blog
from blog.schemas import ShowBlog, Blog, User
from fastapi import Response
router = APIRouter(
    prefix="/blog",
    tags=["Blog"]
)
@router.get("",response_model=List[ShowBlog])
def all(db : Session = Depends(get_db),current_user: User = Depends(oauth2.get_current_user)):
   return blog.get_all(db)
@router.post("",status_code=status.HTTP_201_CREATED)
def create(request:Blog,db : Session = Depends(get_db)):
    return blog.create(request,db)
@router.get("/{id}",status_code=status.HTTP_200_OK,response_model=ShowBlog)
def show(id: int, response : Response ,db : Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail=f"Blog id {id} not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail' : f"Blog id {id} not found"}
    return blog
@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete(id : int, db : Session = Depends(get_db)):
    return blog.delete(id,db)
@router.put("/{id}",status_code=status.HTTP_202_ACCEPTED)
def update(id : int, request : Blog,db : Session = Depends(get_db)):
    return blog.update(id,request,db)

