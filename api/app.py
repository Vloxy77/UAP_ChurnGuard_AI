"""
app.py
REST API Flask untuk ChurnGuard AI.
Menyediakan:
- GET  /            : Informasi dasar & daftar endpoint API
- GET  /health      : Status server dan kesiapan model
- POST /api/predict : Endpoint prediksi churn pelanggan (JSON)
"""

from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from flask import Flask, jsonify, request

app = Flask(__name__)

# Path dinamis ke folder models/ (satu level di atas folder api/)
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

xgb_model = None
rf_model = None
metadata = {}

try:
    if (MODELS_DIR / "xgb_model.pkl").exists():
        xgb_model = joblib.load(MODELS_DIR / "xgb_model.pkl")
    if (MODELS_DIR / "rf_model.pkl").exists():
        rf_model = joblib.load(MODELS_DIR / "rf_model.pkl")
    if (MODELS_DIR / "metadata.pkl").exists():
        metadata = joblib.load(MODELS_DIR / "metadata.pkl")
except Exception as exc:
    print(f"[WARNING] Gagal memuat model saat startup: {exc}")


def build_recommendation(prob: float, payload: dict) -> list[str]:
    """Membuat rekomendasi aksi retensi otomatis berdasarkan risiko & profil input."""
    recs = []
    if prob >= 0.7:
        recs.append("Prioritas Tinggi: Hubungi pelanggan segera melalui tim retensi.")
        recs.append("Tawarkan diskon tagihan sementara atau paket loyalitas eksklusif.")
    elif prob >= 0.4:
        recs.append("Prioritas Sedang: Kirim survei kepuasan singkat & penawaran bundling.")
    else:
        recs.append("Risiko Rendah: Pertahankan layanan dan jadwalkan follow-up berkala.")

    monthly_rev = payload.get("MonthlyRevenue")
    if isinstance(monthly_rev, (int, float)) and monthly_rev > 70:
        recs.append("Tagihan bulanan cukup tinggi: Pertimbangkan opsi paket yang lebih hemat.")

    monthly_min = payload.get("MonthlyMinutes")
    if isinstance(monthly_min, (int, float)) and monthly_min < 150:
        recs.append("Pemakaian menit rendah: Edukasi pelanggan terkait manfaat paket/kuota saat ini.")

    return recs


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "service": "ChurnGuard AI REST API",
        "version": "1.0.0",
        "endpoints": {
            "health": "GET /health",
            "predict": "POST /api/predict",
        },
        "available_models": {
            "xgboost": xgb_model is not None,
            "random_forest": rf_model is not None,
        },
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "models_dir": str(MODELS_DIR),
        "xgboost_loaded": xgb_model is not None,
        "random_forest_loaded": rf_model is not None,
        "metadata_loaded": bool(metadata),
    })


@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    model_name = str(data.get("model", "xgboost")).lower()
    threshold = float(data.get("threshold", 0.50))

    # Pilih model
    if model_name in ("xgb", "xgboost"):
        model = xgb_model
        used_model = "xgboost"
    elif model_name in ("rf", "random_forest", "random forest"):
        model = rf_model
        used_model = "random_forest"
    else:
        return jsonify({"error": "Parameter 'model' harus 'xgboost' atau 'random_forest'."}), 400

    if model is None:
        return jsonify({
            "error": f"Model '{used_model}' belum tersedia atau gagal dimuat dari {MODELS_DIR}."
        }), 503

    # Ambil input fitur pelanggan
    raw_features = data.get("features", data)
    feature_names = metadata.get("feature_names")

    if feature_names:
        # Gunakan nilai median/modus default jika tersedia di metadata
        defaults = metadata.get("medians") or metadata.get("defaults") or {}
        row = {col: raw_features.get(col, defaults.get(col, 0)) for col in feature_names}
        X = pd.DataFrame([row], columns=feature_names)
    else:
        # Fallback jika metadata.pkl belum menyimpan daftar feature_names
        if not isinstance(raw_features, dict) or not raw_features:
            return jsonify({"error": "Data 'features' JSON tidak valid atau kosong."}), 400
        cleaned = {k: v for k, v in raw_features.items() if k not in ("model", "threshold")}
        X = pd.DataFrame([cleaned])

    try:
        probs = model.predict_proba(X)[0]
        churn_prob = float(probs[1]) if len(probs) > 1 else float(probs[0])
    except Exception as exc:
        return jsonify({"error": f"Gagal menjalankan prediksi: {exc}"}), 500

    is_churn = churn_prob >= threshold
    if churn_prob >= max(threshold, 0.70):
        risk_level = "Tinggi"
    elif churn_prob >= threshold:
        risk_level = "Sedang"
    else:
        risk_level = "Rendah"

    return jsonify({
        "model": used_model,
        "threshold": threshold,
        "prediction": "Churn" if is_churn else "Tidak Churn",
        "is_churn": is_churn,
        "churn_probability": round(churn_prob, 4),
        "churn_percentage": round(churn_prob * 100, 2),
        "risk_level": risk_level,
        "recommendations": build_recommendation(churn_prob, raw_features),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
