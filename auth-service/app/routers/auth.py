from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.security.hashing import hash_password, verify_password
from app.security.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    exists = db.query(User).filter(User.email == user.email).first()
    if exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    hashed = hash_password(user.password)
    new = User(email=user.email, password=hashed)
    db.add(new)
    db.commit()
    db.refresh(new)
    return new

@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    """Authenticate user and return access token."""
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid credentials")
    token = create_access_token({"id": db_user.id, "email": db_user.email})
    return {"access_token": token, "token_type": "bearer"}
