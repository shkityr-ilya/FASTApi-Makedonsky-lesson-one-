from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    version="0.0.1"
)

book = ""


@app.get("/", tags=["Просмотреть книгу"])
def get_book():
    return f"Любимая книга: {book}"


class BookBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)


@app.post("/add_book/", tags=["Создать книгу"], status_code=201)
def add_book(addbook: BookBase):
    global book
    book = addbook.name
