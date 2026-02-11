from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Rikki Portfolio Service")

# Include API routes
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Hello from Rikki's Dockerized Portfolio API 🚀"}
