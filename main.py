from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "title": "MY LIFE XYZ",
        "author": "Siddhant Jain"
    },
    {
        "id": 2,
        "title": "my life abc",
        "author": "seedhe maut"
    }
]
@app.get("/", response_class=HTMLResponse)
@app.get("/posts", response_class=HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1>"


@app.get("/api/posts")
def get_posts():
    return posts 