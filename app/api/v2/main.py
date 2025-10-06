from fastapi import FastAPI

v2_app = FastAPI()

@v2_app.get("/greet")
async def read_root():
    return {"Hello": "World from v2"}

