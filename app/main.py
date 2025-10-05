from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.messages import router as message_router


# Создаём приложение FastAPI
app = FastAPI(
    title="Messages CRUD",
    openapi_tags=[
        {"name": "messages", "description": "Messages operations"},
    ],
)


# Настраиваем CORS для взаимодействия с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(message_router)

app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
