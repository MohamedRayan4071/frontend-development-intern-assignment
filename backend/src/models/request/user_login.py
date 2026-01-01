from pydantic import BaseModel

class UserLoginRequestDTO(BaseModel):
    email: str
    password: str

class UserRegisterRequestDTO(BaseModel):
    name: str
    email: str
    password: str