from fastapi import FastAPI
from .infrastructure.database.database import Base,engine
from .interface.api import project_api

app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(project_api.router)