from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.book import BookCreate, BookOut
from app.services import crud_books

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/", response_model=BookOut)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return crud_books.create_book(db, book.title, book.author)


@router.get("/", response_model=list[BookOut])
def list_books(db: Session = Depends(get_db)):
    return crud_books.get_books(db)
