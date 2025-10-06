from sqlalchemy.orm import Session
from app.db import models


def create_book(db: Session, title: str, author: str):
    book = models.Book(title=title, author=author)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_books(db: Session):
    return db.query(models.Book).all()
