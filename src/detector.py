import streamlit as st
from ultralytics import YOLO

@st.cache_resource(show_spinner="Memuat model deteksi...")
def load_detector(model_path: str):
    """Muat model satu kali dan gunakan ulang selama sesi aplikasi."""
    return YOLO(model_path)

def predict_image(model, image, confidence: float, allowed_classes: list[str]):
    """Jalankan deteksi dan saring hasil hanya ke kelas sampah yang diizinkan."""
    results = model.predict(source=image, conf=confidence, verbose=False)
    detections = []
    if not results:
        return detections

    names = model.names
    name_map = {int(k): str(v).strip().lower() for k, v in names.items()} if isinstance(names, dict) else {
        i: str(v).strip().lower() for i, v in enumerate(names)
    }
    allowed = {name.strip().lower() for name in allowed_classes}

    for result in results:
        if result.boxes is None:
            continue
        for box in result.boxes:
            class_id = int(box.cls.item())
            label = name_map.get(class_id, "")
            # Objek non-sampah dan kelas yang tidak dikenal otomatis dibuang.
            if label not in allowed:
                continue
            score = float(box.conf.item())
            xyxy = [int(round(v)) for v in box.xyxy[0].tolist()]
            detections.append({
                "label": label,
                "confidence": score,
                "box": xyxy,
            })
    return detections
