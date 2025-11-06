from fastapi import FastAPI
from .infrastructure.database.database import Base,engine
from .interface.api import task_api

app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(task_api.router)