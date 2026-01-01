from fastapi import FastAPI
from routes.auth_route import authRouter

app = FastAPI(
    title="Task Manager API",
    description="A simple FastAPI backend with JWT auth and CRUD operations",
    version="1.0.0"
)

app.include_router(authRouter)

@app.get("/")
def root():
    return {"message": "Welcome to the Task Manager API"}