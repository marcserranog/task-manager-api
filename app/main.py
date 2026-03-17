from fastapi import FastAPI
from app.database import engine, Base
from app.routes import auth, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mi API",
    description="API con FastAPI + PostgreSQL + Redis",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
