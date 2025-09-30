from pydantic import BaseModel, EmailStr, constr

class RegisterUserRequest(BaseModel):
  name: str
  password: constr(min_length=6)
  email: EmailStr
  age: int | None = None