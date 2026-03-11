import cv2
import face_recognition
import numpy as np
from PIL import Image
import os
from app.utils.image_utils import pil_to_cv2

class FaceService:
    def __init__(self, model_path: str = "models/face_detection_yunet_2023mar.onnx"):
        self.model_path = model_path
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"YuNet model not found at {self.model_path}")

        self.detector = cv2.FaceDetectorYN.create(
            model=self.model_path,
            config="",
            input_size=(320, 320),
            score_threshold=0.9,
            nms_threshold=0.3,
            top_k=5000,
            backend_id=cv2.dnn.DNN_BACKEND_OPENCV,
            target_id=cv2.dnn.DNN_TARGET_CPU
        )

    def detect_face(self, cv_image: np.ndarray):
        height, width, _ = cv_image.shape
        self.detector.setInputSize((width, height))
        _, faces = self.detector.detect(cv_image)

        if faces is None or len(faces) == 0:
            return None

        face = faces[0]
        x, y, w, h = map(int, face[:4])
        return (max(0, y), min(width, x + w), min(height, y + h), max(0, x))

    def verify_faces(self, passport_img: Image.Image, camera_img: Image.Image):
        cv_passport = pil_to_cv2(passport_img)
        cv_camera = pil_to_cv2(camera_img)

        loc_passport = self.detect_face(cv_passport)
        loc_camera = self.detect_face(cv_camera)

        if loc_passport is None or loc_camera is None:
            return {"is_same_person": False, "confidence_score": 0.0, "error": "Face not detected"}

        rgb_passport = np.ascontiguousarray(cv_passport[:, :, ::-1])
        rgb_camera = np.ascontiguousarray(cv_camera[:, :, ::-1])

        try:
            enc_p = face_recognition.face_encodings(rgb_passport, [loc_passport], model="small")
            enc_c = face_recognition.face_encodings(rgb_camera, [loc_camera], model="small")
        except:
            enc_p = face_recognition.face_encodings(rgb_passport, [loc_passport], model="large")
            enc_c = face_recognition.face_encodings(rgb_camera, [loc_camera], model="large")

        if not enc_p or not enc_c:
            return {"is_same_person": False, "confidence_score": 0.0, "error": "Encoding failure"}

        results = face_recognition.compare_faces([enc_p[0]], enc_c[0], tolerance=0.6)
        distance = face_recognition.face_distance([enc_p[0]], enc_c[0])[0]

        return {"is_same_person": bool(results[0]), "confidence_score": float(max(0, 1 - distance))}

try:
    face_service = FaceService()
except:
    face_service = None
