from fastapi import FastAPI

from growers import router as growers_router
from plants import router as plants_router

app = FastAPI(title="Plant Shop")
app.include_router(plants_router)
app.include_router(growers_router)
