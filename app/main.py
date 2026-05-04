from fastapi import FastAPI

app = FastAPI(title="FastAPI Lab Project")

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Lab Project"}
