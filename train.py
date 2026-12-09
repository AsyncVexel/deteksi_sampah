"""Contoh pelatihan model YOLO untuk dataset deteksi sampah berformat YOLO."""
from ultralytics import YOLO

# Dataset YAML harus mendefinisikan path, train, val, dan names.
DATA_YAML = "data/waste.yaml"

if __name__ == "__main__":
    model = YOLO("yolo11n.pt")  # bobot awal pretrained; bukan model sampah siap pakai
    model.train(
        data=DATA_YAML,
        epochs=100,
        imgsz=640,
        batch=16,
        project="runs/waste",
        name="detector",
    )
    # Salin runs/waste/detector/weights/best.pt ke models/best.pt
