from fastapi import FastAPI
from app.routes.upload import upload


app = FastAPI()
app.include_router(upload.router)


