from pydantic import BaseModel
from typing import Optional

class PassportValidationResponse(BaseModel):
    is_valid: bool
    error: Optional[str] = None

class FaceVerificationResponse(BaseModel):
    is_same_person: bool
    confidence_score: float
    error: Optional[str] = None
