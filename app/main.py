from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="HealthSearch")
app.include_router(router)
