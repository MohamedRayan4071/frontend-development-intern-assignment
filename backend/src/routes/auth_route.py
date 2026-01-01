from models.request.user_login import UserLoginRequestDTO, UserRegisterRequestDTO
from fastapi.routing import APIRouter
from services.user_service import login as loginService, register as registerService
from exceptions.user_exceptions import UserNotFoundException, CannotCreateUserException

authRouter = APIRouter()

@authRouter.post("/login")
async def login(dto: UserLoginRequestDTO):
    try:
        return await loginService(dto)
    except UserNotFoundException as err:
        return {"error": err.name}
    

@authRouter.post("/register")
async def register(dto: UserRegisterRequestDTO):
    try:
        return await registerService(dto)
    except CannotCreateUserException as err:
        return {"error": err}
    except Exception as err:
        return err