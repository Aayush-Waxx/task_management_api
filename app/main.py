from fastapi import FastAPI
from app.database import Base, engine
from app.routers.auth import router as auth_router
from app.routers.tasks import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple Task Management API")

app.include_router(auth_router)
app.include_router(task_router)

@app.get("/")
def root():
    return {"message": "Task Management API is running"}
