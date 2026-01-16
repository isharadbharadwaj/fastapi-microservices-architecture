from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Service")

app.include_router(auth.router)

@app.get("/")
def root():
    """Root endpoint for auth service."""
    return {"service": "auth"}
