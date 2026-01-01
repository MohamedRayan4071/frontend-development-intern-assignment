from models.request.user_login import UserLoginRequestDTO, UserRegisterRequestDTO
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
import jwt
from exceptions.user_exceptions import UserNotFoundException, CannotCreateUserException

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("MONGO_DB")
SECRET = os.getenv("SECRET")

client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]

def fix_id(document):
    if "_id" in document:
        document["_id"] = str(document["_id"])
    return document


async def login(dto: UserLoginRequestDTO):
    res = await db.users.find_one({"email": dto.email, "password": dto.password})
    if (res):
        token = jwt.encode(fix_id(res), SECRET, algorithm="HS256")
    else: 
        raise UserNotFoundException(name="user not found")
    return {"token": token}

async def register(dto: UserRegisterRequestDTO):
    try:
        res = await db.users.insert_one({"name": dto.name, "email": dto.email, "password": dto.password})
        if (res.acknowledged):
            user = await db.users.find_one({"_id": res.inserted_id})
            return {"token": jwt.encode(fix_id(user), SECRET, algorithm="HS256")}
        
        raise CannotCreateUserException("something went wrong while registeration")
        
    except Exception as err:
        raise err