from fastapi import FastAPI

from backend.api.query_api import router

app = FastAPI()

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Smart Query Optimizer Running"
    }