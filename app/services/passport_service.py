import skimage.transform
import functools

# Monkeypatch skimage.transform.rescale for passporteye compatibility with newer skimage
original_rescale = skimage.transform.rescale
@functools.wraps(original_rescale)
def patched_rescale(*args, **kwargs):
    if 'multichannel' in kwargs:
        multichannel = kwargs.pop('multichannel')
        if 'channel_axis' not in kwargs:
            kwargs['channel_axis'] = -1 if multichannel else None
    return original_rescale(*args, **kwargs)
skimage.transform.rescale = patched_rescale

from passporteye import read_mrz
from mrz.checker.td3 import TD3CodeChecker
from PIL import Image
import io

class PassportService:
    @staticmethod
    def validate_passport(image: Image.Image):
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='JPEG')
        img_bytes = img_byte_arr.getvalue()

        try:
            mrz = read_mrz(img_bytes)
            if mrz is None:
                return {"is_valid": False, "error": "MRZ not detected"}

            mrz_string = mrz.mrz_text
            lines = [line.strip() for line in mrz_string.split('\n') if line.strip()]

            is_valid = False
            if len(lines) == 2:
                checker = TD3CodeChecker("\n".join(lines))
                is_valid = bool(checker)

            return {"is_valid": is_valid}
        except Exception as e:
            return {"is_valid": False, "error": str(e)}

passport_service = PassportService()
