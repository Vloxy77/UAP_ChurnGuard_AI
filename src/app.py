import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="ChurnGuard AI", page_icon="📡", layout="wide")

st.title("📡 ChurnGuard AI")
st.subheader("Prediksi Customer Churn pada Layanan Telekomunikasi")
st.write("Perbandingan Model **Random Forest** dan **XGBoost** menggunakan dataset *Cell2Cell*.")

MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models")
rf_path = os.path.join(MODELS_DIR, "rf_model.pkl")
xgb_path = os.path.join(MODELS_DIR, "xgb_model.pkl")

if not (os.path.exists(rf_path) and os.path.exists(xgb_path)):
    st.warning(
        "File model (`rf_model.pkl` / `xgb_model.pkl`) belum ditemukan di folder `models/`. "
        "Silakan jalankan `notebooks/train_models.ipynb` terlebih dahulu."
    )
else:
    st.success("Model berhasil ditemukan dan siap digunakan!")
