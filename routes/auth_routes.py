from fastapi import APIRouter
from schemas.user_schema import UserRegister, UserLogin, UserResponse

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register(user: UserRegister):

    return {
        "id": "12345",
        "name": user.name,
        "email": user.email
    }


@router.post("/login")
async def login(user: UserLogin):

    return {
        "message": "Login successful",
        "email": user.email
    }