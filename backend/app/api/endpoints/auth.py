from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin, UserRead
from app.core.security import hash_password, verify_password
from app.api.deps import get_current_user

router = APIRouter(prefix='/api/auth', tags=["auth"])

@router.post('/register', response_model=UserRead, status_code=201)
def register(user_in: UserCreate, db: Depends(get_db)):
     existing_user = db.query(User).filter(
        (User.username == user_data.username) | (User.email == user_data.email)
     ).first()

     if existing_user:
        raise HTTPException(
            status_code=400,
            detail='Имя пользователя или Email уже используется'
        )

    hashed_password = hash_password(user_data.password)
   
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post('/login')
def login(response: Response, user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail='Пользователь не авторизован')

    response.set_cookie(
        key='session_id',
        value=str(user.id),
        samesite='lax',
        max_age=604800,
        httponly=True
    )
    return {"message": "Авторизация прошла успешно"}

@router.post('/logout')
def logout(response: Response):
    response.delete_cookie(key="session_id", path="/")
    return {"message": "Вы успешно вышли"}

@router.get("/me", response_model=UserRead)
def get_me(user: User = Depends(get_current_user)):
    return user