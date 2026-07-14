from fastapi import FastAPI

from . import store
from .models import Quiz

# build variant 3
app = FastAPI(title="Quiz service", version="0.1.3")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/quizs")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/quizs")
def create(item: Quiz):
    store.add(item.name)
    return item
