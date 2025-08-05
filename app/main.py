from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import List

from auth import create_token, get_current_user, pwd_context
app = FastAPI()

class User(BaseModel):
    username: str
    password: str

class ToDo(BaseModel):
    title: str
    description: str
    tags: List[str] = []

fake_db = {
    'users':[],
    'todos':[]
}

#хелпер
def get_user(username: str):
    for user in fake_db['users']:
        if user['username'] == username:
            return user
    return None

#эндпоинты
@app.post('/register')
async def register(user: User):
    fake_db['users'].append({
        'username': user.username,
        'password': pwd_context.hash(user.password)
    })
    return {'message': 'Пользователь зарегестрирован'}

@app.get('/todos')
async def get_todos():
    return fake_db['todos']

@app.get('/login')
async def login(user: User):
    db_user = get_user(user.username)
    if not db_user or not pwd_context.verify(user.password, db_user['password']):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    return {'access_token': create_token({'sub': user.username})}
    
@app.post('/todos?tag=work')
async def add_todos(todo: ToDo, current_user: str = Depends(get_current_user)):
    fake_db["todos"].append({
        **todo.dict(),
        "owner": current_user,  
    })
    return {"message": "Todo added"}

@app.patch('/todos/update')
async def update_todos(todo: ToDo, current_user: str = Depends(get_current_user)):
    