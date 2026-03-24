from typing import Optional

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class Blog(BaseModel):
    title: str
    body: str
    published_at: Optional[bool] = False
@app.get("")
def index():
    return {'data':'blog list'}
@app.get("/blog")
def index(limit : int = 10 ,published:bool = True,sort : Optional[str] = None):
    return [limit,published,sort]
@app.get('/blog/unpublished')
def unpublished():
    return {'data':'unpublished'}
@app.get('/blog/{id}')
def show(id: int):
    return {"data": id}
@app.get('/blog/{id}/comments')
def comments(id: int):
    return id
@app.post('/blog')
def create_blog(blog: Blog):
    return f"{blog.title} {blog.body} hi"

