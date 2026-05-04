from app.db.session import Base
from app.models.user import User
from app.models.profile import Profile
from app.models.category import Category
from app.models.post import Post
from app.models.comment import Comment
# Тепер SQLAlchemy бачить Profile і не видає KeyError[cite: 1]