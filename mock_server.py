from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

fake_db = {
    1: {"id": 1, "title": "First QA Post", "body": "Testing local API", "userId": 1}
}

class PostCreate(BaseModel):
    title: str
    body: str
    userId: int

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    if post_id not in fake_db:
        raise HTTPException(status_code=404, detail="Post not found")
    return fake_db[post_id]

@app.post("/posts", status_code=201)
def create_post(post: PostCreate):
    new_id = max(fake_db.keys()) + 1
    created = {"id": new_id, **post.model_dump()}
    fake_db[new_id] = created
    return created
