from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import orders

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Order Service")
app.include_router(orders.router)

@app.get("/")
def root():
    """Root endpoint for order service."""
    return {"service": "order"}
