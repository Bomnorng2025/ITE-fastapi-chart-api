
from fastapi import FastAPI

from app.routers import charts


app = FastAPI(
    title="FastAPI Chart API",
    description="REST API for generating charts and data visualization",
    version="1.0.0"
)


app.include_router(charts.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to FastAPI Chart API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "UP"
    }
