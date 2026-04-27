from fastapi import FastAPI

from app.db.base import Base, engine
from app.models import File, Explanation  # noqa: F401 — registers models with Base

Base.metadata.create_all(engine)

app = FastAPI(title="DevInsight AI", version="1.0.0")

from app.api.routers import router
app.include_router(router)
