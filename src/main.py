from fastapi import FastAPI
from src.config.database import engine, Base
from src.routes.index import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="REST API Users",
    description="Rest api users for tutorial python",
    version="1.0.0"
)

app.include_router(router, prefix="/api")