from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str


class BookOut(BaseModel):
    id: int
    title: str
    author: str

    class Config:
        orm_mode = True
