from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.api.deps import get_db, get_current_user
from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostCreate, PostResponse

router = APIRouter()

@router.get("/", response_model=List[PostResponse])
async def read_posts(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Post).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=PostResponse)
async def create_post(
    post_in: PostCreate, 
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    post = Post(**post_in.model_dump(), owner_id=current_user.id)
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

@router.delete("/{post_id}")
async def delete_post(
    post_id: int, 
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Post).filter(Post.id == post_id))
    post = result.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    await db.delete(post)
    await db.commit()
    return {"message": "Post deleted successfully"}
