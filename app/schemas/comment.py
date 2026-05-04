from pydantic import BaseModel

class CommentBase(BaseModel):
    text: str
    post_id: int

class CommentCreate(CommentBase):
    pass

class CommentResponse(CommentBase):
    id: int
    author_id: int

    class Config:
        from_attributes = True
