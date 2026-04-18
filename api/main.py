from fastapi import FastAPI
from api.routes import detect

app = FastAPI(title="GuardianAI API")

app.include_router(detect.router, prefix="/detect", tags=["Detection"])