from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

# Import all models here so Alembic can discover them
from app.models.user import User
from app.models.profile import Profile
from app.models.category import Category
from app.models.post import Post
from app.models.comment import Comment
