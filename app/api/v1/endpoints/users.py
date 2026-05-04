from fastapi import APIRouter, HTTPException, status
from typing import List, Dict
from app.schemas.user import User, UserCreate, UserUpdate

router = APIRouter()

# Temporary mocked database
mock_db: Dict[int, dict] = {}
current_id = 1

@router.get("/", response_model=List[User])
def read_users():
    return list(mock_db.values())

@router.get("/{user_id}", response_model=User)
def read_user(user_id: int):
    user = mock_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate):
    global current_id
    new_user = user_in.model_dump()
    new_user["id"] = current_id
    mock_db[current_id] = new_user
    current_id += 1
    return new_user

@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, user_in: UserUpdate):
    user = mock_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = user_in.model_dump(exclude_unset=True)
    user.update(update_data)
    mock_db[user_id] = user
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    user = mock_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    del mock_db[user_id]
