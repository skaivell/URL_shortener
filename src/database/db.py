from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(
    url="postgresql+asyncpg://postgres_user:postgres_pass@localhost:6432/postgres_db",
    pool_size=20,
    max_overflow=30
)

new_session = async_sessionmaker(bind=engine, expire_on_commit=False)