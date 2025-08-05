from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from pydantic import BaseModel, Field
from typing import Optional


from auth import create_token, get_current_user, pwd_context
app = FastAPI()

class User(BaseModel):
    username: str
    password: str

class ToDo(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    tags: List[str] = Field(default_factory=list)
    is_completed: bool = False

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

@app.get("/todos")
async def get_todos(tag: str = None, current_user: str = Depends(get_current_user)):
    user_todos = [t for t in fake_db["todos"] if t["owner"] == current_user]
    
    if tag:
        return [t for t in user_todos if tag in t["tags"]]
    return user_todos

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

@app.put("/todos/{todo_id}")
async def update_todo(
    todo_id: int,
    todo: ToDo,
    current_user: str = Depends(get_current_user)
):
    if todo_id >= len(fake_db["todos"]):
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if fake_db["todos"][todo_id]["owner"] != current_user:
        raise HTTPException(status_code=403, detail="Not your todo!")
    
    fake_db["todos"][todo_id] = {**todo.dict(), "owner": current_user}
    return {"message": "Todo updated"}

@app.delete("/todos/{todo_id}")
async def delete_todo(
    todo_id: int,
    current_user: str = Depends(get_current_user)
):
    if todo_id >= len(fake_db["todos"]):
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if fake_db["todos"][todo_id]["owner"] != current_user:
        raise HTTPException(status_code=403, detail="Not your todo!")
    
    fake_db["todos"].pop(todo_id)
    return {"message": "Todo deleted"}

@app.get("/todos/{todo_id}")
async def get_todo(
    todo_id: int,
    current_user: str = Depends(get_current_user)
):
    if todo_id >= len(fake_db["todos"]):
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if fake_db["todos"][todo_id]["owner"] != current_user:
        raise HTTPException(status_code=403, detail="Not your todo!")
    
    return fake_db["todos"][todo_id]
    