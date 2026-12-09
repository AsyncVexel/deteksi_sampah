from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, UnidentifiedImageError

def validate_upload(uploaded_file, allowed_extensions):
    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix not in allowed_extensions:
        raise ValueError("Format harus JPG, JPEG, atau PNG.")
    try:
        uploaded_file.seek(0)
        image = Image.open(uploaded_file)
        image.verify()
        uploaded_file.seek(0)
        image = Image.open(uploaded_file).convert("RGB")
        if image.width < 2 or image.height < 2:
            raise ValueError("Dimensi gambar terlalu kecil.")
        return image
    except (UnidentifiedImageError, OSError):
        raise ValueError("Berkas tidak dapat dibaca sebagai gambar yang valid.")

def render_detections(image, detections):
    output = image.copy()
    draw = ImageDraw.Draw(output)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 16)
    except OSError:
        font = ImageFont.load_default()

    for item in detections:
        x1, y1, x2, y2 = item["box"]
        text = f'{item["label"]} {item["confidence"]:.0%}'
        draw.rectangle((x1, y1, x2, y2), outline="lime", width=max(2, image.width // 250))
        bbox = draw.textbbox((x1, max(0, y1 - 22)), text, font=font)
        draw.rectangle(bbox, fill="lime")
        draw.text((x1, max(0, y1 - 22)), text, fill="black", font=font)
    return output
