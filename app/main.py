from fastapi import FastAPI


app = FastAPI(title='Programer product')


@app.get('/health')
async def get_health():
    return {"message": 'Message'}



