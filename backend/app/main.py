from sqlalchemy import text
from app.database.session import engine
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from app.database.session import engine


app = FastAPI(
    title="DevLens API",
    description="Predictive Code Intelligence Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to DevLens API!",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
@app.get("/api/v1/test")
def test_connection():
    return {
        "success": True,
        "message": "Frontend and backend are ready for connection!"
    }
@app.get("/api/v1/database-test")
def test_database():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            value = result.scalar()

        return {
            "success": True,
            "message": "PostgreSQL connection successful!",
            "result": value
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }