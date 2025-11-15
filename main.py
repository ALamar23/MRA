# main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
import models
from routers import users, vehicles, maintenance

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Maintenance Report App (MRA) API",
    version="1.0.0",
)

# If you ever serve frontend from another port (like React), CORS helps:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev; lock down later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve files from ./frontend at /frontend
app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")


@app.get("/")
def root():
    return {"message": "MRA backend is running"}


app.include_router(users.router)
app.include_router(vehicles.router)
app.include_router(maintenance.router)
