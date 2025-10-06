from fastapi import FastAPI
from app.db import database, models
from app.routers import auth, books, websocket
from app.middleware.logging_middleware import LoggingMiddleware

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FastAPI Cookbook Demo")

app.add_middleware(LoggingMiddleware)
app.include_router(auth.router)
app.include_router(books.router)
app.include_router(websocket.router)


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Cookbook Demo"}
