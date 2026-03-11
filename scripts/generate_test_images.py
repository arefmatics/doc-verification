from PIL import Image, ImageDraw, ImageFont
import os

def generate_face_image(filename, text="Face"):
    img = Image.new('RGB', (400, 400), color=(73, 109, 137))
    d = ImageDraw.Draw(img)
    # Draw a simple face
    d.ellipse([100, 100, 300, 300], fill=(255, 200, 150)) # head
    d.ellipse([140, 160, 170, 190], fill=(0, 0, 0)) # left eye
    d.ellipse([230, 160, 260, 190], fill=(0, 0, 0)) # right eye
    d.arc([150, 200, 250, 250], start=0, end=180, fill=(0, 0, 0)) # mouth
    img.save(filename)
    print(f"Generated {filename}")

def generate_mrz_image(filename):
    img = Image.new('RGB', (800, 200), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    # Simulated MRZ for a passport (TD3)
    line1 = "P<UTOERIKSSON<<ANNA探MARIA<<<<<<<<<<<<<<<<<<"
    line2 = "L898902C36UTO7408122F1204159ZE184226B<<<<<10"

    # In a real scenario, we'd need a font that looks like OCR-B
    # Since we might not have it, we just write text.
    # passporteye might fail to read this without a proper OCR-B font and high contrast.
    # But for API testing, we just need *some* image.
    try:
        d.text((10, 50), line1, fill=(0, 0, 0))
        d.text((10, 100), line2, fill=(0, 0, 0))
    except:
        pass

    img.save(filename)
    print(f"Generated {filename}")

if __name__ == "__main__":
    os.makedirs("test_data", exist_ok=True)
    generate_face_image("test_data/face1.jpg")
    generate_face_image("test_data/face2.jpg")
    generate_mrz_image("test_data/passport.jpg")
