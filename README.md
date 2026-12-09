# Aplikasi Deteksi Jenis Sampah

Aplikasi Streamlit untuk mendeteksi objek sampah menggunakan model object detection YOLO hasil pelatihan khusus.

## Fitur
- Unggah JPG/JPEG/PNG.
- Menampilkan label kelas, confidence score, dan bounding box.
- Hanya menerima kelas yang ada pada `WASTE_CLASSES`.
- Objek non-sampah/kelas di luar whitelist diabaikan.
- Validasi berkas dan pesan kesalahan yang informatif.
- Model dimuat sekali menggunakan `st.cache_resource`.

## Struktur proyek
```text
aplikasi_deteksi_sampah/
├── app.py
├── config.py
├── train.py
├── requirements.txt
├── README.md
├── models/
│   └── best.pt                 # tambahkan sendiri setelah melatih model
├── data/
│   └── waste.yaml.example
└── src/
    ├── __init__.py
    ├── detector.py
    └── utils.py
```

## 1. Instalasi
Disarankan menggunakan Python 3.10 atau 3.11.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

## 2. Siapkan model terlatih (wajib)
Aplikasi ini memerlukan bobot YOLO yang dilatih untuk **deteksi sampah**, bukan bobot YOLO umum. Letakkan hasil terbaik bernama `best.pt` di `models/best.pt`.

Dataset harus berupa object detection berformat YOLO, dengan anotasi bounding box. Contoh struktur:
```text
waste_dataset/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

Salin `data/waste.yaml.example` menjadi `data/waste.yaml`, lalu sesuaikan path dan nama kelas dengan dataset. Nama kelas harus konsisten dengan daftar `WASTE_CLASSES` di `config.py`.

Latih model:
```bash
python train.py
```
Setelah pelatihan, salin `runs/waste/detector/weights/best.pt` ke `models/best.pt`.

> Contoh kelas bawaan: cardboard, glass, metal, paper, plastic, trash. Ubah sesuai dataset dan pastikan seluruh kelas benar-benar kategori sampah.

## 3. Jalankan aplikasi
```bash
streamlit run app.py
```
Buka alamat lokal yang ditampilkan Streamlit (biasanya http://localhost:8501).

## 4. Deploy
Untuk Streamlit Community Cloud atau layanan sejenis:
1. Unggah seluruh source code ke repositori Git.
2. Pastikan `app.py` dan `requirements.txt` berada di root.
3. Sediakan `models/best.pt` pada lingkungan deploy. Jika ukuran file terlalu besar untuk Git, gunakan penyimpanan model yang didukung platform dan unduh saat proses deployment dengan mekanisme rahasia/akses yang aman.
4. Atur aplikasi untuk menjalankan `streamlit run app.py`.

Jangan menyimpan token atau kredensial akses di source code. Periksa batas ukuran file dan memori pada platform deployment.

## Cara kerja penyaringan non-sampah
Model deteksi dilatih dengan kelas sampah saja. Selain itu, `predict_image()` menerapkan whitelist kelas dari `config.py`; hasil dengan label lain dibuang. Jika tidak ada deteksi yang lolos, aplikasi menampilkan pesan bahwa objek sampah yang sesuai tidak ditemukan.

**Batasan penting:** whitelist tidak menjamin semua objek non-sampah ditolak. Jika model salah mengklasifikasikan orang/hewan/rumah sebagai salah satu kelas sampah, prediksi tersebut masih mungkin muncul. Untuk meningkatkan penolakan, gunakan dataset beragam dan contoh negatif (non-sampah) saat pelatihan/evaluasi, ukur false positive, dan pertimbangkan model/strategi open-set atau verifikasi tambahan. Jangan menganggap confidence score sebagai jaminan kebenaran.
