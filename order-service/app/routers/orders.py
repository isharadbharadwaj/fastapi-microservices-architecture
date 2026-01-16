from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import httpx
from typing import List
from app.core.database import get_db
from app.models.order import Order
from app.models.order_item import OrderItem
from app.schemas.order import OrderCreate, OrderResponse
from app.core.config import PRODUCT_SERVICE_URL, JWT_SECRET, JWT_ALGORITHM
from jose import jwt

router = APIRouter(prefix="/orders", tags=["orders"])
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Validate JWT token and return user payload."""
    token = credentials.credentials
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

@router.post("/", response_model=OrderResponse)
def create_order(
    payload: OrderCreate, 
    db: Session = Depends(get_db), 
    credentials: HTTPAuthorizationCredentials = Depends(security),
    user=Depends(get_current_user)
):
    """Create a new order with validation and stock management."""
    total = 0.0
    token = credentials.credentials
    headers = {"Authorization": f"Bearer {token}"}
    
    with httpx.Client(timeout=10.0) as client:
        for it in payload.items:
            r = client.get(f"{PRODUCT_SERVICE_URL}/products/{it.product_id}", headers=headers)
            if r.status_code != 200:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Product {it.product_id} not available")
            prod = r.json()
            if prod["stock"] < it.quantity:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Insufficient stock for {it.product_id}")
            total += prod["price"] * it.quantity

        order = Order(user_id=user["id"], total=total, status="created")
        db.add(order)
        db.commit()
        db.refresh(order)

        for it in payload.items:
            oi = OrderItem(order_id=order.id, product_id=it.product_id, quantity=it.quantity)
            db.add(oi)
            r = client.post(f"{PRODUCT_SERVICE_URL}/products/{it.product_id}/decrement", params={"qty": it.quantity}, headers=headers)
            if r.status_code != 200:
                db.rollback()
                raise HTTPException(status_code=500, detail="Failed to decrement stock")
        db.commit()
        db.refresh(order)
        return order

@router.get("/me", response_model=List[OrderResponse])
def list_my_orders(db: Session = Depends(get_db), user=Depends(get_current_user)):
    """List all orders for the current user."""
    return db.query(Order).filter(Order.user_id == user["id"]).all()
