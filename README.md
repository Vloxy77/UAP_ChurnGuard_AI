# 🛡️ ChurnGuard AI — Telecom Customer Retention Analytics

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?style=for-the-badge&logo=flask&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-72.01%25-22D3EE?style=for-the-badge)
![Random Forest](https://img.shields.io/badge/Random%20Forest-71.67%25-6366F1?style=for-the-badge)

## 👋 Perkenalan Proyek

**ChurnGuard AI** adalah platform analitik *end-to-end* berbasis *Machine Learning* untuk memprediksi risiko pelanggan telekomunikasi berhenti berlangganan (*customer churn*) menggunakan dataset **Cell2Cell** (`51.047 baris × 58 kolom`).

Proyek ini dikembangkan untuk memenuhi **Ujian Akhir Praktikum (UAP) Pembelajaran Mesin** dengan pendekatan yang tidak hanya fokus pada akurasi model, tetapi juga siap digunakan secara nyata melalui:
* **Dashboard Interaktif Streamlit** (tema *Dark Cyber-Telemetry*) untuk simulasi prediksi tunggal, analisis batch CSV, kalkulasi dampak bisnis (*Revenue at Risk*), serta visualisasi *Feature Importance*.
* **REST API Berbasis Flask** (`api/app.py`) agar model prediksi dapat diintegrasikan dengan aplikasi eksternal melalui HTTP JSON.

**Identitas Pengembang:**
* **Nama:** Ahmad Ramadhan
* **NIM:** 202510370110112
* **Program Studi:** Informatika — Universitas Muhammadiyah Malang
* **Repository:** `Vloxy77/UAP_ChurnGuard_AI`

---

## ✨ Fitur Utama

1. **Simulasi Prediksi Tunggal (*Single Customer Prediction*)**
   * Pengguna dapat memasukkan metrik utama pelanggan (*Tagihan Bulanan*, *Menit Pemakaian/Bulan*, dan *Biaya Langganan Tetap*), sementara fitur lainnya otomatis diisi menggunakan nilai median/modus dataset Cell2Cell.
   * Menampilkan *Gauge Chart* probabilitas risiko churn serta **Rekomendasi Aksi Retensi Otomatis**.
2. **Threshold Tuning Dinamis (`0.10` – `0.90`)**
   * Slider ambang batas di sidebar memungkinkan pengguna mengatur sensitivitas deteksi churn secara *real-time* (default `0.40`).
   * Sangat relevan untuk menangani *imbalanced dataset* agar tim bisnis dapat menyeimbangkan *precision* dan *recall*.
3. **Batch Prediction & Revenue at Risk (Upload CSV)**
   * Mampu memproses puluhan ribu baris pelanggan sekaligus (misalnya `cell2celltrain.csv` / `cell2cellholdout.csv`).
   * Otomatis menghitung **Revenue at Risk / Bulan** (total `MonthlyRevenue` dari pelanggan yang terdeteksi berisiko churn).
   * Dilengkapi filter level risiko (*Tinggi / Sedang / Rendah*) dan tombol **Download Hasil Prediksi (.CSV)**.
4. **Perbandingan Model & Feature Importance (Plotly)**
   * Grafik horizontal interaktif menampilkan **Top 10 Fitur Paling Berpengaruh** pada model XGBoost.
   * Tabel perbandingan metrik evaluasi antara **XGBoost** dan **Random Forest**.
5. **REST API Ready (Flask)**
   * Endpoint `GET /health` untuk memeriksa kesiapan server dan status pemuatan model.
   * Endpoint `POST /api/predict` untuk prediksi churn pelanggan dalam format JSON lengkap dengan `risk_level` dan `recommendations`.

---

## 📸 Tampilan Dashboard

### 1. Halaman Utama & Simulasi Prediksi
Menampilkan *hero banner*, 4 kartu KPI utama (*Model Aktif*, *Akurasi XGBoost*, *Akurasi Random Forest*, *Threshold Aktif*), sidebar konfigurasi model & *threshold slider*, serta form parameter pelanggan.

![Dashboard Utama ChurnGuard AI](assets/dashboard_home.png)

### 2. Batch Prediction & Revenue at Risk (Upload CSV)
Pada pengujian terhadap **51.047 pelanggan**, sistem mendeteksi **9.556 pelanggan (18,7%)** berisiko churn dengan estimasi **Revenue at Risk sebesar $561.711,94 per bulan**, dilengkapi filter risiko (*Tinggi/Sedang/Rendah*) dan tombol ekspor `.CSV`.

![Batch Prediction & Revenue at Risk](assets/batch_prediction.png)

### 3. Top 10 Fitur Paling Berpengaruh & Perbandingan Model
Visualisasi *Feature Importance* dari **XGBoost** serta tabel perbandingan performa evaluasi antara **XGBoost** dan **Random Forest**.

![Feature Importance & Perbandingan Model](assets/feature_importance.png)

---

## 📊 Evaluasi Model & Insight Data

### Perbandingan Performa Model

| Model | Accuracy (%) | F1-Score | Keterangan |
| :--- | :---: | :---: | :--- |
| **XGBoost** *(Direkomendasikan)* | **72.01%** | **0.2063** | Unggul di seluruh metrik evaluasi |
| **Random Forest** | 71.67% | 0.1408 | Model pembanding (*baseline ensemble*) |

### Top 10 Fitur Paling Berpengaruh (XGBoost)
Berdasarkan grafik *Feature Importance*, faktor utama yang memengaruhi keputusan pelanggan untuk *churn* adalah:
1. `CurrentEquipmentDays` *(Usia pemakaian perangkat saat ini)*
2. `RetentionCalls` *(Jumlah panggilan ke tim retensi)*
3. `MonthsInService` *(Lama berlangganan)*
4. `HandsetRefurbished` *(Status perangkat rekondisi)*
5. `HandsetWebCapable` *(Kemampuan akses web perangkat)*
6. `MonthlyMinutes` *(Total menit pemakaian bulanan)*
7. `PercChangeMinutes` *(Perubahan persentase menit pemakaian)*
8. `RespondsToMailOffers` *(Respons terhadap penawaran surat/promo)*
9. `TotalRecurringCharge` *(Total biaya langganan tetap)*
10. `CreditRating` *(Peringkat kredit pelanggan)*

---

## 🗂️ Struktur Folder Proyek

```text
UAP_ChurnGuard_AI/
├── .streamlit/
│   └── config.toml         # Konfigurasi tema Dark Cyber-Telemetry Streamlit
├── api/
│   ├── app.py              # REST API Flask (GET /, GET /health, POST /api/predict)
│   └── requirements.txt    # Dependency khusus REST API
├── assets/
│   ├── dashboard_home.png
│   ├── batch_prediction.png
│   └── feature_importance.png
├── models/
│   ├── xgb_model.pkl       # Model utama XGBoost
│   ├── rf_model.pkl        # Model pembanding Random Forest
│   └── metadata.pkl        # Metadata fitur & nilai default
├── notebooks/
│   └── train_models.ipynb  # Proses EDA, preprocessing, training, & evaluasi model
├── src/
│   └── app.py              # Aplikasi utama Dashboard Streamlit
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 🚀 Cara Menjalankan Proyek Secara Lokal

### 1. Clone Repository & Aktifkan Virtual Environment
```powershell
git clone https://github.com/Vloxy77/UAP_ChurnGuard_AI.git
cd UAP_ChurnGuard_AI
python -m venv .venv
.\.venv\Scripts\activate
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
pip install -r api/requirements.txt
```

### 3. Jalankan Dashboard Streamlit
```powershell
streamlit run src/app.py
```
Akses dashboard di browser melalui `http://localhost:8501`.

### 4. Jalankan REST API Flask *(Opsional / Terminal Terpisah)*
```powershell
python api/app.py
```
Server API akan berjalan di `http://127.0.0.1:5000`.

---

## 🔌 Dokumentasi REST API

### `GET /health`
Memeriksa status server dan memastikan file model berhasil dimuat.
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/health"
```

### `POST /api/predict`
Mengirim data fitur pelanggan untuk mendapatkan prediksi risiko churn beserta rekomendasi retensi.
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/predict" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"model":"xgboost","threshold":0.4,"features":{"MonthlyRevenue":85.5,"MonthlyMinutes":120,"MonthlyCharge":60.0}}'
```

Contoh respons JSON:
```json
{
  "churn_percentage": 26.9,
  "churn_probability": 0.269,
  "is_churn": false,
  "model": "xgboost",
  "prediction": "Tidak Churn",
  "risk_level": "Rendah",
  "threshold": 0.4,
  "recommendations": [
    "Risiko Rendah: Pertahankan layanan dan jadwalkan follow-up berkala.",
    "Tagihan bulanan cukup tinggi: Pertimbangkan opsi paket yang lebih hemat.",
    "Pemakaian menit rendah: Edukasi pelanggan terkait manfaat paket/kuota saat ini."
  ]
}
```

---

## 💡 Referensi Tanya Jawab (Catatan Presentasi UAP)

* **Kenapa memilih XGBoost sebagai model utama?**
  XGBoost mengungguli Random Forest pada dataset Cell2Cell baik dari sisi *Accuracy* (**72.01%** vs 71.67%) maupun *F1-Score* (**0.2063** vs 0.1408) karena algoritma *gradient boosting* lebih efektif menangkap pola kesalahan prediksi secara bertahap pada data tabular berukuran besar.
* **Kenapa nilai F1-Score relatif kecil meskipun akurasi ~72%?**
  Karena dataset `cell2celltrain.csv` mengalami *class imbalance* (jumlah pelanggan *Tidak Churn* jauh lebih banyak daripada *Churn*). Pada kondisi ini, model default cenderung memprioritaskan kelas mayoritas. Oleh karena itu, dashboard dilengkapi fitur **Threshold Tuning** agar tim bisnis dapat menurunkan ambang batas (misalnya ke `0.40`) untuk menangkap lebih banyak pelanggan berisiko churn.
* **Apa arti bisnis dari fitur `Revenue at Risk`?**
  Fitur ini menjumlahkan `MonthlyRevenue` dari seluruh pelanggan yang diprediksi *Churn*. Pada uji batch terhadap 51.047 pelanggan dengan threshold `0.40`, ditemukan **9.556 pelanggan berisiko churn** dengan potensi pendapatan hilang sebesar **$561.711,94/bulan**—angka ini membantu perusahaan menentukan anggaran program retensi secara terukur.
* **Bagaimana penanganan kolom teks/kategori saat upload CSV?**
  Sistem mengambil urutan kolom langsung dari model (`feature_names_in_` / `get_booster().feature_names`), otomatis membuang kolom non-fitur seperti `CustomerID` dan `Churn`, serta mengonversi kolom kategorikal (misalnya `ServiceArea`, `MaritalStatus`) menjadi representasi numerik sebelum diprediksi.
