

from fastapi import FastAPI

app = FastAPI(
    title="GlowAI API",
    description="AI-powered personalized skincare platform",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to GlowAI API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "GlowAI Backend"
    }
