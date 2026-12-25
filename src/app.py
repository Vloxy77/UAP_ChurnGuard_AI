import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="ChurnGuard AI",
    page_icon="📡",
    layout="wide"
)

# Path folder models & data
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATA_PATH = os.path.join(BASE_DIR, "data", "cell2celltrain.csv")

@st.cache_resource
def load_assets():
    rf_model = joblib.load(os.path.join(MODELS_DIR, "rf_model.pkl"))
    xgb_model = joblib.load(os.path.join(MODELS_DIR, "xgb_model.pkl"))
    metadata = joblib.load(os.path.join(MODELS_DIR, "metadata.pkl"))
    return rf_model, xgb_model, metadata

@st.cache_data
def load_defaults(feature_names, num_cols, cat_cols):
    defaults = {}
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
        for col in feature_names:
            if col in df.columns:
                if col in num_cols:
                    defaults[col] = float(df[col].median())
                else:
                    mode_val = df[col].mode()
                    defaults[col] = str(mode_val[0]) if len(mode_val) > 0 else "Unknown"
    return defaults

try:
    rf_model, xgb_model, metadata = load_assets()
except Exception as e:
    st.error(f"Gagal memuat model dari folder `models/`: {e}")
    st.stop()

feature_names = metadata["feature_names"]
num_cols = metadata["num_cols"]
cat_cols = metadata["cat_cols"]
encoders = metadata["encoders"]
results_df = pd.DataFrame(metadata["results"])
defaults = load_defaults(feature_names, num_cols, cat_cols)

# Header
st.title("📡 ChurnGuard AI")
st.markdown(
    "**Prediksi Customer Churn pada Layanan Telekomunikasi** menggunakan perbandingan model "
    "**Random Forest** dan **XGBoost** (*Cell2Cell Dataset — 51.047 baris, 58 kolom*)."
)

# Tabs
tab1, tab2, tab3 = st.tabs(["🔮 Prediksi Churn", "📊 Perbandingan Model", "ℹ️ Tentang Proyek"])

with tab1:
    st.subheader("Simulasi Prediksi Pelanggan")
    st.write("Ubah beberapa parameter utama pelanggan di bawah ini untuk memprediksi risiko berhenti berlangganan (*Churn*):")

    model_choice = st.radio(
        "Pilih Model:",
        ["XGBoost (Direkomendasikan)", "Random Forest", "Bandingkan Keduanya"],
        horizontal=True
    )

    with st.form("churn_form"):
        col1, col2, col3 = st.columns(3)

        # Ambil fitur numerik penting jika ada di dataset
        user_inputs = {}
        key_features = [
            ("MonthlyRevenue", "Tagihan Bulanan (USD)", 0.0, 500.0),
            ("MonthlyMinutes", "Menit Pemakaian / Bulan", 0.0, 5000.0),
            ("TotalRecurringCharge", "Biaya Langganan Tetap", 0.0, 300.0),
            ("MonthsInService", "Lama Berlangganan (Bulan)", 0.0, 100.0),
            ("CustomerCareCalls", "Jumlah Telepon CS", 0.0, 100.0),
            ("DroppedCalls", "Jumlah Panggilan Terputus", 0.0, 100.0),
            ("OverageMinutes", "Menit Melebihi Kuota", 0.0, 2000.0),
            ("AgeHH1", "Usia Pelanggan (HH1)", 0.0, 100.0),
            ("IncomeGroup", "Kelompok Pendapatan (0-9)", 0.0, 9.0),
        ]

        cols = [col1, col2, col3]
        idx = 0
        for feat, label, min_v, max_v in key_features:
            if feat in feature_names:
                default_val = float(defaults.get(feat, min_v))
                default_val = max(min_v, min(max_v, default_val))
                with cols[idx % 3]:
                    user_inputs[feat] = st.number_input(
                        label, min_value=min_v, max_value=max_v, value=default_val
                    )
                idx += 1

        submitted = st.form_submit_button("🔍 Prediksi Sekarang", use_container_width=True)

    if submitted:
        # Susun 1 baris data lengkap sesuai urutan feature_names
        row = {}
        for col in feature_names:
            if col in user_inputs:
                row[col] = user_inputs[col]
            elif col in num_cols:
                row[col] = float(defaults.get(col, 0.0))
            else:
                val = str(defaults.get(col, encoders[col].classes_[0]))
                le = encoders[col]
                if val in le.classes_:
                    row[col] = int(le.transform([val])[0])
                else:
                    row[col] = 0

        input_df = pd.DataFrame([row])[feature_names]

        st.divider()
        st.markdown("### Hasil Prediksi")

        def show_result(name, model, container):
            pred = model.predict(input_df)[0]
            proba = model.predict_proba(input_df)[0]
            churn_prob = proba[1] * 100
            with container:
                if pred == 1:
                    st.error(f"**{name}: BERISIKO CHURN**")
                else:
                    st.success(f"**{name}: AMAN (TIDAK CHURN)**")
                st.metric("Probabilitas Churn", f"{churn_prob:.2f}%")
                st.progress(float(proba[1]))

        if model_choice == "XGBoost (Direkomendasikan)":
            show_result("XGBoost", xgb_model, st.container())
        elif model_choice == "Random Forest":
            show_result("Random Forest", rf_model, st.container())
        else:
            c1, c2 = st.columns(2)
            show_result("XGBoost", xgb_model, c1)
            show_result("Random Forest", rf_model, c2)

with tab2:
    st.subheader("Evaluasi & Perbandingan Model")
    st.dataframe(results_df, use_container_width=True)

    metrics = ["Accuracy", "Precision", "Recall", "F1-Score"]
    fig, ax = plt.subplots(figsize=(8, 4))
    x = np.arange(len(metrics))
    width = 0.35

    rf_vals = results_df[results_df["Model"] == "Random Forest"][metrics].values.flatten()
    xgb_vals = results_df[results_df["Model"] == "XGBoost"][metrics].values.flatten()

    ax.bar(x - width/2, rf_vals, width, label="Random Forest", color="#4C78A8")
    ax.bar(x + width/2, xgb_vals, width, label="XGBoost", color="#F58518")
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("Skor")
    ax.set_title("Perbandingan Performa Random Forest vs XGBoost")
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    st.pyplot(fig)

    st.info(
        "**Analisis:** Model **XGBoost** unggul pada seluruh metrik evaluasi dibandingkan **Random Forest** "
        "(Accuracy 72,01% vs 71,67% dan F1-Score 0,2083 vs 0,1408). Nilai *Recall* yang relatif rendah disebabkan "
        "oleh ketidakseimbangan kelas (*class imbalance*) pada data pelanggan *churn*."
    )

with tab3:
    st.subheader("Tentang ChurnGuard AI")
    st.markdown("""
    - **Nama:** Ahmad Ramadhan  
    - **NIM:** 202510370110112  
    - **Program Studi:** Informatika, Universitas Muhammadiyah Malang  
    - **Tema UAP:** Technology (`Tabular`)  
    - **Dataset:** *Cell2Cell Telecom Churn* (`51.047` baris × `58` kolom)  
    - **Model:** Random Forest Classifier vs XGBoost Classifier  
    """)
