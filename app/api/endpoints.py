from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import PassportValidationResponse, FaceVerificationResponse
from app.services.passport_service import passport_service
from app.services.face_service import face_service
from app.utils.image_utils import preprocess_image
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/validate-passport", response_model=PassportValidationResponse)
async def validate_passport(image: UploadFile = File(...)):
    try:
        content = await image.read()
        processed_img = preprocess_image(content)
        result = passport_service.validate_passport(processed_img)
        return result
    except Exception as e:
        logger.error(f"Error validating passport: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/verify-face", response_model=FaceVerificationResponse)
async def verify_face(
    passport_photo: UploadFile = File(...),
    camera_photo: UploadFile = File(...)
):
    if face_service is None:
        raise HTTPException(status_code=503, detail="Face verification service not initialized")

    try:
        p_content = await passport_photo.read()
        c_content = await camera_photo.read()

        p_img = preprocess_image(p_content)
        c_img = preprocess_image(c_content)

        result = face_service.verify_faces(p_img, c_img)
        return result
    except Exception as e:
        logger.error(f"Error verifying faces: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
