# ChurnGuard AI: Prediksi Customer Churn pada Layanan Telekomunikasi

Proyek Ujian Akhir Praktikum (UAP) Pembelajaran Mesin — Program Studi Informatika, Universitas Muhammadiyah Malang.

## Identitas
- **Nama:** Ahmad Ramadhan
- **NIM:** 202510370110112
- **Tema:** Technology
- **Tipe Data:** Tabular (`cell2celltrain.csv`)

## Deskripsi Proyek
ChurnGuard AI adalah aplikasi web berbasis machine learning untuk memprediksi apakah seorang pelanggan layanan telekomunikasi berisiko berhenti berlangganan (*churn*). Proyek ini membandingkan dua model klasifikasi tabular: **Random Forest** dan **XGBoost**.

## Struktur Folder
```text
UAP_ChurnGuard_AI/
├── data/               # Simpan file cell2celltrain.csv di sini
├── notebooks/          # Notebook EDA, preprocessing, training & evaluasi model
├── models/             # File model hasil training (.pkl)
├── src/                # Aplikasi web Streamlit (app.py)
├── requirements.txt    # Daftar dependensi Python
├── .gitignore          # File yang diabaikan Git
└── README.md           # Dokumentasi proyek
```

## Langkah Instalasi & Menjalankan Aplikasi
1. Clone repositori ini:
   ```bash
   git clone https://github.com/Vloxy77/UAP_ChurnGuard_AI.git
   cd UAP_ChurnGuard_AI
   ```
2. Buat dan aktifkan virtual environment (opsional, direkomendasikan):
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   ```
3. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
4. Letakkan dataset `cell2celltrain.csv` ke dalam folder `data/`.
5. Jalankan `notebooks/train_models.ipynb` untuk melatih model dan menyimpan file `.pkl` ke folder `models/`.
6. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run src/app.py
   ```

## Tautan Demo Langsung
- *(Tambahkan tautan Streamlit Community Cloud di sini setelah deploy)*
