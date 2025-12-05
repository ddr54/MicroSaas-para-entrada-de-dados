from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserDataBase(BaseModel):
    name: str | None = None
    address: str | None = None
    numero: str | None = None
    complemento: str | None = None
    cep: str | None = None
    hospital: str | None = None


class UserDataCreate(UserDataBase):
    pass


class UserDataResponse(UserDataBase):
    id: int

    class Config:
        orm_mode = True
