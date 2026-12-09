import os

APP_TITLE = "Deteksi Jenis Sampah"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
DEFAULT_CONFIDENCE = 0.35

# Harus sama persis dengan nama kelas pada dataset/model terlatih.
WASTE_CLASSES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash",
]
