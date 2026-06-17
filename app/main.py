from fastapi import FastAPI
from app.routers.media import router as media_router
from app.routers.tags import router as tags_router
from app.routers.auth import router as auth_router


app = FastAPI(title="Personal Media Tracker")
app.include_router(media_router)
app.include_router(tags_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message":"Media Tracker API is running"}

