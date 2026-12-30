from fastapi import FastAPI

from .animals import router as animals_router
from .tickets import router as tickets_router

app = FastAPI()
app.include_router(animals_router)
app.include_router(tickets_router)
