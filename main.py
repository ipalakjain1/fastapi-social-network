from fastapi import FastAPI
from routes.auth_routes import router as auth_router

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Backend is running"}
app.include_router(auth_router)