from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.database import connect_to_mongo, close_mongo_connection
from app.routes import auth, users, quizzes, badges, leaderboard

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Connect to MongoDB
    await connect_to_mongo()
    yield
    # Shutdown: Close MongoDB connection
    await close_mongo_connection()

app = FastAPI(
    title="StemQuest API",
    description="A STEM-focused quiz platform backend powered by FastAPI and MongoDB.",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(quizzes.router)
app.include_router(badges.router)
app.include_router(leaderboard.router)

@app.get("/", tags=["Health"])
async def root():
    return {"message": "Welcome to StemQuest API! Visit /docs for interactive documentation."}

@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "database": "MongoDB (Motor Async)"}
