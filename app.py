import os
import streamlit as st
from PIL import Image
from src.detector import load_detector, predict_image
from src.utils import validate_upload, render_detections
from config import APP_TITLE, ALLOWED_EXTENSIONS, DEFAULT_CONFIDENCE, WASTE_CLASSES, MODEL_PATH

st.set_page_config(page_title=APP_TITLE, page_icon="♻️", layout="wide")
st.title("♻️ Deteksi Jenis Sampah")
st.write("Unggah gambar JPG atau PNG untuk mendeteksi objek sampah. Model hanya menerima kelas yang ditentukan pada daftar kelas sampah.")

with st.sidebar:
    st.header("Pengaturan Deteksi")
    confidence = st.slider("Ambang kepercayaan", 0.10, 0.95, DEFAULT_CONFIDENCE, 0.05)
    st.caption("Prediksi di bawah ambang ini tidak akan ditampilkan.")
    st.markdown("**Kelas yang diizinkan**")
    st.write(", ".join(WASTE_CLASSES))

uploaded = st.file_uploader("Pilih gambar", type=["jpg", "jpeg", "png"])
if uploaded is not None:
    try:
        image = validate_upload(uploaded, ALLOWED_EXTENSIONS)
        left, right = st.columns(2)
        with left:
            st.subheader("Gambar masukan")
            st.image(image, use_container_width=True)
        if not os.path.exists(MODEL_PATH):
            st.error(f"Model belum ditemukan: `{MODEL_PATH}`. Letakkan model hasil pelatihan bernama `best.pt` pada folder `models/`.")
            st.stop()
        with st.spinner("Memuat model dan menganalisis gambar..."):
            model = load_detector(MODEL_PATH)
            detections = predict_image(model, image, confidence, WASTE_CLASSES)
        with right:
            st.subheader("Hasil deteksi")
            if not detections:
                st.warning("Tidak ditemukan objek sampah yang sesuai. Pastikan gambar berisi sampah dari kelas yang didukung dan coba gambar yang lebih jelas.")
            else:
                annotated = render_detections(image, detections)
                st.image(annotated, caption="Kotak pembatas menunjukkan lokasi objek sampah.", use_container_width=True)
                for i, item in enumerate(detections, 1):
                    st.success(f"{i}. {item['label']} — kepercayaan {item['confidence']:.1%}")
                    st.caption(f"Koordinat kotak: x1={item['box'][0]}, y1={item['box'][1]}, x2={item['box'][2]}, y2={item['box'][3]}")
    except ValueError as exc:
        st.error(f"File tidak valid: {exc}")
    except Exception as exc:
        st.error(f"Terjadi kesalahan saat memproses gambar: {exc}")
        st.info("Coba unggah gambar JPG/PNG lain. Jika masalah berlanjut, periksa versi dependensi dan file model.")

st.divider()
st.caption("Catatan: hasil model merupakan prediksi otomatis dan dapat keliru. Objek di luar kelas sampah yang dilatih akan diabaikan.")
