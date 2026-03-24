from typing import List
from urllib import request

from fastapi import FastAPI, Response, HTTPException
from fastapi.params import Depends
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from starlette import status

from blog import models, schemas, hashing
from blog.database import engine, SessionLocal, Base, get_db
from blog.hashing import Hash
from blog.routers import blog, user, authentication
from blog.schemas import Blog, ShowBlog, User, ShowUser
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)
