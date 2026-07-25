from fastapi import FastAPI, Request, HTTPException, status
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
#tell fast api to import templates from the directory
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
posts: list[dict] = [
    {
        "id": 1,
        "title": "MY LIFE XYZ",
        "author": "Siddhant Jain",
        "content": "yeah buddy loghtweight"
    },
    {
        "id": 2,
        "title": "my life abc",
        "author": "seedhe maut",
        "content": "yeah buddy tera bhai"
    },
    {
        "id": 3,
        "title": "my life def",
        "author": "sidscreek",
        "content": "yeah buddy tera bhai"
    },
    {
        "id": 4,
        "title": "my life hij",
        "author": "siddu_daddy",
        "content": "yeah buddy tera bhai"
    },
]
@app.get("/",include_in_schema="False")
@app.get("/posts",include_in_schema="False")
def home(request: Request):
    return templates.TemplateResponse(request=request, name="home.html", context={"posts": posts, "title": "Home"})
#@app.get("/posts",include_in_schema="False")
def post(request: Request):
    return templates.TemplateResponse(request=request, name="post.html", context={"title":"Posts"})
#since these are more frontend heavy we dont want them to show in docs 
@app.get("/api/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post  
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")