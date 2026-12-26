from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="Smart BMS API"
)

app.include_router(router)