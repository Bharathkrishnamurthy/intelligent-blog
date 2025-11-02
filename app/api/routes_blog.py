from fastapi import APIRouter

router=APIRouter(prefix="/blog", tags=["Blog"])

# decorator to define a GET endpoint at /blog/
@router.get("/")

# fuction to handle requests to the /blog/ endpoint
def get_all_blogs():
    return {"message": "List of all blogs"}

@router.get("/{blog_id}")
def get_blog(blog_id: int):
    return {"message": f"Details of blog {blog_id}"}