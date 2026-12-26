# 📡 ChurnGuard AI — Telecom Customer Churn Prediction

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![XGBoost](https://img.shields.io/badge/XGBoost-189AB4?style=for-the-badge) ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

**ChurnGuard AI** adalah aplikasi *dashboard* analitik prediktif berbasis Machine Learning untuk mendeteksi risiko pelanggan telekomunikasi berhenti berlangganan (*customer churn*). Proyek ini dibuat untuk memenuhi **Ujian Akhir Praktikum (UAP) Pembelajaran Mesin** dengan tema **Technology (Tabular)**.

---

## 🌐 Tautan Demo Langsung

* **Live App (Streamlit Community Cloud):** https://uapchurnguardai-kkxatedmkcsvddupxuryfs.streamlit.app
* **Repositori GitHub:** https://github.com/Vloxy77/UAP_ChurnGuard_AI

---

## ✨ Fitur Utama

* **Dashboard Dark Cyber-Telemetry:** Antarmuka modern dan responsif dengan tema gelap (*glassmorphism*), navigasi *sidebar* interaktif, serta visualisasi berbasis **Plotly**.
* **Simulasi Prediksi Real-Time:** Memprediksi risiko *churn* pelanggan berdasarkan parameter utama (tagihan bulanan, menit pemakaian, lama berlangganan, jumlah telepon CS, panggilan terputus, dan lainnya) yang ditampilkan dengan **Gauge Chart** interaktif.
* **Perbandingan 2 Model:** Mendukung pemilihan model **XGBoost**, **Random Forest**, atau membandingkan prediksi keduanya secara bersamaan.
* **Rekomendasi Retensi:** Memberikan saran tindakan bisnis otomatis berdasarkan status prediksi pelanggan (*Aman* atau *Risiko Tinggi*).

---

## 📊 Dataset

* **Nama Dataset:** Cell2Cell Telecom Churn (`data/cell2celltrain.csv`)
* **Ukuran Dataset:** `51.047` baris × `58` kolom
* **Pembagian Data:**
  * Data Latih (*Train*): `40.837` baris × `56` fitur
  * Data Uji (*Test*): `10.210` baris × `56` fitur

---

## 📈 Hasil Evaluasi & Perbandingan Model

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | 0.7167 (71,67%) | 0.5590 | 0.0806 | 0.1408 |
| **XGBoost (Terbaik)** | **0.7201 (72,01%)** | **0.5629** | **0.1278** | **0.2083** |

**Analisis Singkat:**

* Model **XGBoost** unggul pada seluruh metrik evaluasi dibandingkan **Random Forest** (akurasi lebih tinggi **+0,34%** dan F1-Score **0,2083** vs **0,1408**).
* Nilai *Recall* yang relatif rendah merupakan karakteristik umum pada dataset *customer churn* karena ketidakseimbangan kelas (*imbalanced dataset*), di mana jumlah pelanggan yang bertahan jauh lebih banyak dibandingkan pelanggan yang berhenti berlangganan.

---

## 🗂️ Struktur Proyek

```text
UAP_ChurnGuard_AI/
├── data/
│   └── cell2celltrain.csv       # Dataset Cell2Cell Telecom Churn
├── models/
│   ├── metadata.pkl             # Metadata fitur, encoder, dan hasil evaluasi
│   ├── rf_model.pkl             # Model Random Forest (terkompresi)
│   └── xgb_model.pkl            # Model XGBoost
├── notebooks/
│   └── train_models.ipynb       # Notebook preprocessing, training, & evaluasi
├── src/
│   └── app.py                   # Aplikasi web dashboard Streamlit
├── requirements.txt             # Daftar dependensi Python
└── README.md                    # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Secara Lokal

1. **Clone repositori ini:**

   ```bash
   git clone https://github.com/Vloxy77/UAP_ChurnGuard_AI.git
   cd UAP_ChurnGuard_AI
   ```

2. **Buat dan aktifkan *virtual environment*:**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instal seluruh dependensi:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan dashboard Streamlit:**

   ```bash
   streamlit run src/app.py
   ```

---

## 👤 Identitas Pengembang

* **Nama:** Ahmad Ramadhan
* **NIM:** 202510370110112
* **Program Studi:** Informatika
* **Institusi:** Universitas Muhammadiyah Malang