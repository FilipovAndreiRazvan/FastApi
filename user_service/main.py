from fastapi import FastAPI
from .infrastructure.database.database import Base,engine
from .interface.api import user_api

app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(user_api.router)