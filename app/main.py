from fastapi import FastAPI
from app.api.endpoints import router as api_router
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="Document Validation and Face Verification API",
    description="API for passport MRZ validation and face verification using YuNet and face_recognition.",
    version="1.0.0"
)

app.include_router(api_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
