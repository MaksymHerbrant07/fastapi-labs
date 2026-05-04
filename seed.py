# У seed.py
import asyncio
from app.db.session import SessionLocal
from app.db.base import Base # Це важливо!
from app.models.user import User
from app.models.post import Post
from app.models.category import Category
from app.crud.crud_user import get_password_hash

async def seed_data():
    async with SessionLocal() as db:
        # Seed users
        user1 = User(email="admin@example.com", full_name="Admin User", hashed_password=get_password_hash("admin"))
        user2 = User(email="test@example.com", full_name="Test User", hashed_password=get_password_hash("test"))
        
        db.add_all([user1, user2])
        await db.commit()
        await db.refresh(user1)

        # Seed categories
        cat1 = Category(name="Technology")
        cat2 = Category(name="Health")
        
        db.add_all([cat1, cat2])
        await db.commit()
        await db.refresh(cat1)

        # Seed posts
        post1 = Post(title="First Tech Post", content="All about tech", owner_id=user1.id, category_id=cat1.id)
        post2 = Post(title="Healthy Habits", content="Eat an apple every day", owner_id=user1.id, category_id=cat2.id)
        
        db.add_all([post1, post2])
        await db.commit()

        print("Database seeded successfully with initial data!")

if __name__ == "__main__":
    asyncio.run(seed_data())
