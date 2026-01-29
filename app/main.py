from fastapi import FastAPI
from .routers import users
from .database import init_models

app = FastAPI(title="Reflection App")

app.include_router(users.router)

@app.on_event("startup")
async def startup():
    await init_models()

@app.get("/")
async def root():
    return {"msg": "Reflection API is running 🚀"}
