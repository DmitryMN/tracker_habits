from fastapi import FastAPI
from api import habits

app = FastAPI()
app.include_router(habits.router, tags=['/habits'])

@app.get('/')
async def root():
    return {
        "message": "Добро пожаловать в Умный трекер привычек!",
        "docs": "/docs",
        "version": "1.0.0"
    }