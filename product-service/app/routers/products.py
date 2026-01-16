from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse
from app.core.config import JWT_SECRET, JWT_ALGORITHM
from jose import jwt

router = APIRouter(prefix="/products", tags=["products"])
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Validate JWT token and return user payload."""
    token = credentials.credentials
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

@router.post("/", response_model=ProductResponse)
def create_product(payload: ProductCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Create a new product."""
    p = Product(**payload.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.get("/", response_model=List[ProductResponse])
def list_products(db: Session = Depends(get_db), user=Depends(get_current_user)):
    """List all products."""
    return db.query(Product).all()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Get a product by ID."""
    p = db.query(Product).filter(Product.id == product_id).first()
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return p

@router.post("/{product_id}/decrement")
def decrement_stock(product_id: int, qty: int = 1, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Decrement product stock by specified quantity."""
    p = db.query(Product).filter(Product.id == product_id).first()
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    if p.stock < qty:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")
    p.stock -= qty
    db.commit()
    return {"ok": True, "product_id": product_id, "new_stock": p.stock}
