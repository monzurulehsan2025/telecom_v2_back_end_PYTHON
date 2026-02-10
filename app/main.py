from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import metrics, platform

app = FastAPI(title="Telecom API", version="2.0.0")

# Set up CORS (standard for most web apps)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(metrics.router)
app.include_router(platform.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Telecom API", "status": "UP"}
