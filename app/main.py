from fastapi import FastAPI

from app.core.session import engine
from app.admin import register_admin


app = FastAPI(title='Company Api')


@app.get('/health')
async def get_health():
    return {"message": 'Message'}


register_admin(app, engine)