from fastapi import FastAPI
from routers.home import router as home_router
from routers.health import router as health_router
from routers.commands import router as commands_router

app = FastAPI(title="ATLAS API")

app.include_router(home_router)
app.include_router(health_router)
app.include_router(commands_router)
