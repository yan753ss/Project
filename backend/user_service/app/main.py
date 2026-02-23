from fastapi import FastAPI
from pydantic import BaseModel
from passlib.context import CryptContext

app = FastAPI()
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

users = {}

class User(BaseModel):
    email: str
    password: str

@app.post("/register")
def register(user: User):
    hashed = pwd.hash(user.password[:72])
    users[user.email] = hashed
    print(users)  # для проверки, что пользователь добавился
    return {"status": "registered"}


@app.post("/login")
def login(user: User):
    pwd_to_check = user.password[:72]
    if user.email in users and pwd.verify(pwd_to_check, users[user.email]):
        return {"status": "authorized"}
    return {"error": "invalid credentials"}


