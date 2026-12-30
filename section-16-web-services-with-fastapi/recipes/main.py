from fastapi import FastAPI

from .router import router

app = FastAPI(title="Recipe Service")
app.include_router(router)
