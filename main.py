from fastapi import FastAPI
from routers import links, health, redirect

app = FastAPI()

app.include_router(links.router)
app.include_router(health.router)
app.include_router(redirect.router)