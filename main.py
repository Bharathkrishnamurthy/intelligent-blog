# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Intelligent Blog - Dev", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # adjust in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}

@app.get("/info", tags=["info"])
def app_info():
    return {"author":"Bharath k", "version":"0.1.0", "description":"Intelligent Blog Application"}

blogs=[]

class Blog(BaseModel):
    id:int
    title:str
    content:str

@app.get("/blogs", response_model=List[Blog], tags=["Blogs"])
def get_blogs():
    return blogs

@app.get("/blogs/{blog_id}", response_model=Blog, tags=["Blogs"])
def get_blog(blog_id:int):
    for blog in blogs:
        if blog.id==blog_id:
            return blog
        raise HTTPException(status_code=404, detail="Blog not found")
    

@app.post("/blogs", response_model=Blog, tags=["Blogs"])
def create_blog(blog: Blog):
    blogs.append(blog)
    return blog


@app.put("/blogs/{blog_id}", response_model=Blog, tags=["Blogs"])
def update_blog(blog_id: int, updated_blog: Blog):
    for i, blog in enumerate(blogs):
        if blog.id == blog_id:
            blogs[i] = updated_blog
            return updated_blog
    raise HTTPException(status_code=404, detail="Blog not found")


@app.delete("/blogs/{blog_id}", tags=["Blogs"])
def delete_blog(blog_id: int):
    for i, blog in enumerate(blogs):
        if blog.id == blog_id:
            blogs.pop(i)
            return {"message": "Blog deleted successfully"}
    raise HTTPException(status_code=404, detail="Blog not found")
