from fastapi import FastAPI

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
    return {
        "status": "healthy"
    }