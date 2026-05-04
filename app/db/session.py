from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base # Додай declarative_base сюди!

# Переконайся, що пароль тут збігається з POSTGRES_PASSWORD у файлі .env
DATABASE_URL = "postgresql+asyncpg://postgres:postgres@db:5432/fastapi_db"

engine = create_async_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

# Створюємо Base тут
Base = declarative_base()

async def get_db():
    async with SessionLocal() as session:
        yield session