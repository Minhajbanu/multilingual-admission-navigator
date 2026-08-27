# from fastapi import FastAPI

# app = FastAPI(
#     title="Multilingual Admission Navigator",
#     description="AI-powered admission assistance system for technical education",
#     version="0.1.0",
# )


# @app.get("/")
# def root():
#     return {
#         "message": "Multilingual Admission Navigator API is running"
#     }


# @app.get("/health")
# def health_check():
#     return {
#         "status": "healthy"
#     }

from fastapi import FastAPI
from sqlalchemy import text

from backend.app.database import engine

app = FastAPI(
    title="Multilingual Admission Navigator",
    description="AI-powered admission assistance system for technical education",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Multilingual Admission Navigator API is running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }