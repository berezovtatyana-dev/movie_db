from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import init_db, engine, AsyncSessionLocal, Base
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title='База данных фильмов API',
    description='API для поиска фильмов с возможностью создания списка',
    version='1.0.0',
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']

)

app.include_router(users.router)
app.include_router(sessions.router)
app.include_router(movie.router)

@app.get('/', tags=['Служебное'])
async def root():
    return {'message': 'Добро пожаловать в сервис "Поиск фильмов"'}
