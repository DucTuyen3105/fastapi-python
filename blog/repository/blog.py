from sqlalchemy.orm import Session

from .. import models
from ..hashing import Hash
from ..schemas import User, Blog
from fastapi import Response
from fastapi import Depends, HTTPException, status

def get_all(db:Session):
    blogs = db.query(models.Blog).all()
    return blogs
def create(request:Blog,db:Session):
    new_blog = models.Blog(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog
def delete(id:int,db:Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).delete(synchronize_session=False)
    db.commit()
    return 'done'
def update(id : int, blog : Blog,db :Session):
    blog_existing = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog_existing.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog id {id} not found")
    blog_existing.update(blog.dict())
    db.commit()
    return 'updated successfully'
def show(id: int, response : Response ,db : Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail=f"Blog id {id} not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail' : f"Blog id {id} not found"}
    return blog

