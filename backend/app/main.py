from fastapi import FastAPI

from app.routes import auth

app = FastAPI()

app.include_router(auth.router)

# rodar dev: fastapi dev app/main.py

# libs auxiliares
# pytest + httpx -> tests
# pydantic-settings -> classes Settings para validar env vars