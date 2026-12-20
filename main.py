from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BookModel(BaseModel):
    book: str

book: str = ''

@app.post('/')
def write_book(payload: BookModel) -> None:
    global book
    book = payload.book


@app.get('/')
def get_book() -> str:
    return f'Favorite book is: {book}'