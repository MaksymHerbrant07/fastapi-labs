from fastapi import FastAPI
import app.db.base  # Ensures all models are evaluated for relationships
from app.api.v1.router import api_router

app = FastAPI(title="FastAPI Lab Project")

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Lab Project API"}
