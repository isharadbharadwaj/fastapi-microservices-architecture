from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import products

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Service")

app.include_router(products.router)

@app.on_event("startup")
def seed_data():
    """Seed initial product data if database is empty."""
    from app.core.database import SessionLocal
    from app.models.product import Product
    from sqlalchemy.exc import OperationalError
    import time
    
    max_retries = 5
    db = None
    for attempt in range(max_retries):
        try:
            test_db = SessionLocal()
            test_db.query(Product).limit(1).all()
            test_db.close()
            break
        except (OperationalError, Exception) as e:
            if test_db:
                test_db.close()
            if attempt < max_retries - 1:
                time.sleep(2)
                continue
            else:
                print(f"Database not available after {max_retries} attempts: {e}")
                return
    
    db = SessionLocal()
    try:
        if db.query(Product).count() == 0:
            demo = [
                Product(name="Widget", description="A useful widget", price=9.99, stock=100),
                Product(name="Gadget", description="A fancy gadget", price=19.99, stock=50),
                Product(name="Doohickey", description="Mystery item", price=4.99, stock=200),
            ]
            db.add_all(demo)
            db.commit()
    except Exception as e:
        print(f"Error seeding data: {e}")
    finally:
        db.close()

@app.get("/")
def root():
    """Root endpoint for product service."""
    return {"service": "product"}
