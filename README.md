# 📡 ChurnGuard AI — Telecom Customer Churn Prediction

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![XGBoost](https://img.shields.io/badge/XGBoost-189AB4?style=for-the-badge) ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white) ![Status](https://img.shields.io/badge/Status-Live%20Deployed-22D3EE?style=for-the-badge)

> **Ujian Akhir Praktikum (UAP) Pembelajaran Mesin**\
> **Tema:** Technology (`Tabular Data`) — *Predictive Analytics for Telecom Customer Retention*

---

## 📑 Daftar Isi

 1. [Deskripsi Proyek](#-deskripsi-proyek)
 2. [Tautan Demo & Repositori](#-tautan-demo--repositori)
 3. [Latar Belakang & Tujuan](#-latar-belakang--tujuan)
 4. [Deskripsi Dataset](#-deskripsi-dataset)
 5. [Tahapan Preprocessing & Modeling](#-tahapan-preprocessing--modeling)
 6. [Hasil Evaluasi & Perbandingan Model](#-hasil-evaluasi--perbandingan-model)
 7. [Tampilan Dashboard & Visualisasi](#-tampilan-dashboard--visualisasi)
 8. [Analisis & Kesimpulan](#-analisis--kesimpulan)
 9. [Struktur Proyek](#-struktur-proyek)
10. [Cara Menjalankan Secara Lokal](#-cara-menjalankan-secara-lokal)
11. [Identitas Pengembang](#-identitas-pengembang)

---

## 📌 Deskripsi Proyek

**ChurnGuard AI** adalah sistem analitik prediktif berbasis *Machine Learning* yang dirancang untuk memprediksi risiko pelanggan telekomunikasi berhenti berlangganan (*customer churn*). Proyek ini membandingkan dua algoritma *ensemble learning* populer (**Random Forest** dan **XGBoost**) serta mengintegrasikannya ke dalam *web dashboard* interaktif bertema **Dark Cyber-Telemetry / Command Center** menggunakan **Streamlit** dan **Plotly**.

---

## 🌐 Tautan Demo & Repositori

* **Live App (Streamlit Community Cloud):** <https://uapchurnguardai-kkxatedmkcsvddupxuryfs.streamlit.app>
* **Repositori GitHub:** <https://github.com/Vloxy77/UAP_ChurnGuard_AI>

---

## 🎯 Latar Belakang & Tujuan

Dalam industri telekomunikasi, biaya untuk mendapatkan pelanggan baru (*Customer Acquisition Cost*) jauh lebih tinggi dibandingkan mempertahankan pelanggan lama. Oleh karena itu, deteksi dini terhadap pelanggan yang berisiko *churn* menjadi langkah strategis yang krusial.

**Tujuan utama proyek ini:**

1. Mengolah dan membersihkan dataset tabular berskala besar (*Cell2Cell Telecom Churn*).
2. Membangun serta membandingkan performa model klasifikasi **Random Forest** dan **XGBoost**.
3. Mengevaluasi model menggunakan metrik **Accuracy**, **Precision**, **Recall**, dan **F1-Score**.
4. Menyediakan antarmuka web interaktif untuk simulasi prediksi *churn* secara *real-time* beserta rekomendasi tindakan retensi.

---

## 📊 Deskripsi Dataset

* **Nama Dataset:** Cell2Cell Telecom Churn (`data/cell2celltrain.csv`)
* **Jenis Data:** Tabular (Klasifikasi Biner)
* **Ukuran Awal Dataset:** `51.047` baris × `58` kolom
* **Target Prediksi:** `Churn` (`Yes` / `1` = Berhenti berlangganan, `No` / `0` = Bertahan)
* **Pembagian Data (*Train-Test Split*):**
  * **Data Latih (*Train*):** `40.837` baris × `56` fitur (`80%`)
  * **Data Uji (*Test*):** `10.210` baris × `56` fitur (`20%`)

### Fitur Utama yang Digunakan pada Simulasi Dashboard

| Nama Fitur | Deskripsi |
| :--- | :--- |
| `MonthlyRevenue` | Total tagihan bulanan pelanggan (USD) |
| `MonthlyMinutes` | Rata-rata menit pemakaian per bulan |
| `TotalRecurringCharge` | Biaya langganan tetap per bulan (USD) |
| `MonthsInService` | Lama masa berlangganan pelanggan (bulan) |
| `CustomerCareCalls` | Frekuensi panggilan ke layanan pelanggan (CS) |
| `DroppedCalls` | Jumlah panggilan yang terputus |
| `OverageMinutes` | Jumlah menit pemakaian di atas kuota |
| `AgeHH1` | Usia kepala rumah tangga / pelanggan utama |
| `IncomeGroup` | Kelompok tingkat pendapatan pelanggan (skala 0–9) |

---

## ⚙️ Tahapan Preprocessing & Modeling

### 1. Data Preprocessing

1. **Penanganan Nilai Hilang (*Missing Values*):**
   * Kolom numerik diisi menggunakan nilai **median**.
   * Kolom kategorikal diisi menggunakan nilai **modus**.
2. **Encoding Fitur Kategorikal:**
   * Seluruh fitur bertipe kategorikal dikonversi menjadi numerik menggunakan **`LabelEncoder`**, dan objek encoder disimpan di `models/metadata.pkl` untuk konsistensi saat inferensi di aplikasi web.
3. **Splitting Data:**
   * Dataset dibagi menjadi `80%` data latih dan `20%` data uji secara terukur.

### 2. Arsitektur Model yang Dibandingkan

* **Random Forest Classifier:**
  * Algoritma *bagging* berbasis kumpulan pohon keputusan (*decision trees*) yang dilatih secara paralel.
  * Menggunakan kompresi model (`compress=3`) agar ukuran file tetap ringan dan optimal saat di-*deploy* ke GitHub serta Streamlit Cloud.
* **XGBoost Classifier (*Extreme Gradient Boosting*):**
  * Algoritma *gradient boosting* yang membangun pohon secara sekuensial untuk memperbaiki kesalahan prediksi dari pohon sebelumnya.

---

## 📈 Hasil Evaluasi & Perbandingan Model

Evaluasi dilakukan pada **10.210 data uji** dengan hasil perbandingan sebagai berikut:

| No | Model | Accuracy | Precision | Recall | F1-Score |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | **Random Forest** | 0.7167 (`71,67%`) | 0.5590 | 0.0806 | 0.1408 |
| 2 | **XGBoost (Terbaik)** | **0.7201 (`72,01%`)** | **0.5629** | **0.1278** | **0.2083** |

### Perbandingan Singkat

* **Selisih Accuracy:** XGBoost unggul **+0,34%** dibanding Random Forest.
* **Selisih F1-Score:** XGBoost unggul **+0,0675** dibanding Random Forest (`0.2083` vs `0.1408`).
* **Selisih Recall:** XGBoost mampu menangkap lebih banyak pelanggan *churn* aktual (`12,78%` vs `8,06%`).

---

## 🖼️ Tampilan Dashboard & Visualisasi

### 1. Halaman Utama Dashboard (*Command Center*)

![Dashboard ChurnGuard AI](assets/dashboard_home.jpg)

### 2. Simulasi Prediksi & Perbandingan *Gauge Chart*

Pada contoh simulasi menggunakan nilai default dataset, **XGBoost** menghasilkan probabilitas *churn* sebesar **25,9%** dan **Random Forest** sebesar **33,7%**, sehingga keduanya mengklasifikasikan pelanggan sebagai **AMAN (TIDAK CHURN)**.

![Simulasi Prediksi ChurnGuard AI](assets/prediction_gauge.png)

### 3. Evaluasi & Komparasi Performa Model

![Perbandingan Model Random Forest vs XGBoost](assets/model_comparison.png)

---

## 💡 Analisis & Kesimpulan

1. **Model Terbaik:** **XGBoost** terbukti lebih unggul pada seluruh metrik evaluasi dibandingkan **Random Forest** pada dataset tabular *Cell2Cell Telecom Churn*.
2. **Karakteristik Imbalanced Dataset:** Nilai *Recall* yang masih relatif rendah (`0.1278` pada XGBoost dan `0.0806` pada Random Forest) merupakan hal yang umum pada kasus *customer churn*, karena proporsi pelanggan yang bertahan jauh lebih besar dibandingkan pelanggan yang berhenti berlangganan.
3. **Implementasi Bisnis:** Dengan menggabungkan prediksi probabilitas dan *Gauge Chart* interaktif, tim retensi dapat dengan cepat mengidentifikasi pelanggan berisiko tinggi dan memberikan intervensi berupa promo, penyesuaian paket, atau peningkatan layanan.

---

## 🗂️ Struktur Proyek

```text
UAP_ChurnGuard_AI/
├── assets/
│   ├── dashboard_home.jpg       # Screenshot halaman utama dashboard
│   ├── prediction_gauge.png     # Screenshot simulasi prediksi & Gauge Chart
│   └── model_comparison.png     # Screenshot tabel & grafik perbandingan model
├── data/
│   └── cell2celltrain.csv       # Dataset Cell2Cell Telecom Churn (51.047 × 58)
├── models/
│   ├── metadata.pkl             # Metadata fitur, encoder, dan hasil evaluasi
│   ├── rf_model.pkl             # Model Random Forest (terkompresi)
│   └── xgb_model.pkl            # Model XGBoost
├── notebooks/
│   └── train_models.ipynb       # Notebook preprocessing, training, & evaluasi
├── src/
│   └── app.py                   # Aplikasi web dashboard Streamlit (Cyber-Telemetry)
├── .gitignore                   # Konfigurasi file yang diabaikan Git
├── requirements.txt             # Daftar dependensi Python
└── README.md                    # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Secara Lokal

### 1. Clone Repositori

```bash
git clone https://github.com/Vloxy77/UAP_ChurnGuard_AI.git
cd UAP_ChurnGuard_AI
```

### 2. Buat dan Aktifkan Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instal Seluruh Dependensi

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi Streamlit

```bash
streamlit run src/app.py
```

Aplikasi akan terbuka secara otomatis di browser pada alamat `http://localhost:8501`.

---

## 👤 Identitas Pengembang

| Informasi | Detail |
| :--- | :--- |
| **Nama** | Ahmad Ramadhan |
| **NIM** | 202510370110112 |
| **Program Studi** | Teknik Informatika |
| **Institusi** | Universitas Muhammadiyah Malang |
| **Mata Kuliah** | Praktikum Pembelajaran Mesin (UAP) |