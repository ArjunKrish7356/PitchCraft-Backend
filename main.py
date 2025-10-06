from fastapi import FastAPI
from app.api.v1.routes import v1_app
from app.api.v2.main import v2_app

app = FastAPI()

app.mount("/api/v1", v1_app)
app.mount("/api/v2", v2_app)