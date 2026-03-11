from PIL import Image, ExifTags
import io
import numpy as np

def preprocess_image(image_bytes: bytes, max_size: int = 800) -> Image.Image:
    img = Image.open(io.BytesIO(image_bytes))
    try:
        exif = img._getexif()
        if exif:
            orientation = exif.get(274)
            if orientation == 3: img = img.rotate(180, expand=True)
            elif orientation == 6: img = img.rotate(270, expand=True)
            elif orientation == 8: img = img.rotate(90, expand=True)
    except: pass

    if img.mode != "RGB": img = img.convert("RGB")

    w, h = img.size
    if max(w, h) > max_size:
        scale = max_size / max(w, h)
        img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    return img

def pil_to_cv2(pil_image: Image.Image) -> np.ndarray:
    return np.array(pil_image)[:, :, ::-1].copy()
