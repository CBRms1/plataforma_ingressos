from fastapi import FastAPI
from routes import auth

app = FastAPI()

app.include_router(auth.router)

# libs auxiliares
# pytest + httpx -> tests
# pydantic-settings -> classes Settings para validar env vars