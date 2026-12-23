from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BookSchema(BaseModel):
    name: str

book: BookSchema = BookSchema(name='')

@app.post('/')
def write_book(payload: BookSchema) -> BookSchema:
    global book
    book.name = payload.name
    return book


@app.get('/')
def get_book() -> dict:
    return {'message': f'Favorite book is: {book.name}'}
