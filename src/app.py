from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

# =========================================================
# 1. KONFIGURASI HALAMAN & TEMA DARK CYBER-TELEMETRY
# =========================================================
st.set_page_config(
    page_title="ChurnGuard AI — Telecom Retention Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background-color: #0B1120;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background-color: #0F172A;
    border-right: 1px solid rgba(99, 102, 241, 0.2);
}

/* Hero Banner */
.hero-card {
    background: linear-gradient(135deg, #1E1B4B 0%, #0F172A 55%, #083344 100%);
    border: 1px solid rgba(99, 102, 241, 0.35);
    border-radius: 16px;
    padding: 26px 30px;
    margin-bottom: 22px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}
.hero-title {
    font-size: 2rem;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(90deg, #E0E7FF, #22D3EE);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-subtitle {
    color: #CBD5E1;
    font-size: 0.96rem;
    margin-top: 8px;
    margin-bottom: 14px;
}
.badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.glass-badge {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #E2E8F0;
}

/* KPI Cards */
.kpi-card {
    background: #111827;
    border: 1px solid rgba(99, 102, 241, 0.22);
    border-radius: 14px;
    padding: 18px 20px;
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: rgba(34, 211, 238, 0.55);
}
.kpi-label {
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    font-weight: 600;
}
.kpi-value {
    font-size: 1.65rem;
    font-weight: 800;
    color: #F8FAFC;
    margin-top: 4px;
}
.kpi-sub {
    font-size: 0.8rem;
    color: #22D3EE;
    margin-top: 2px;
}

/* Recommendation Box */
.rec-box {
    background: rgba(30, 41, 59, 0.75);
    border-left: 4px solid #22D3EE;
    border-radius: 8px;
    padding: 14px 18px;
    margin-top: 12px;
}

/* Tabs Styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: #0F172A;
    padding: 6px;
    border-radius: 12px;
    border: 1px solid rgba(99, 102, 241, 0.2);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    padding: 8px 18px;
    color: #94A3B8;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background-color: rgba(99, 102, 241, 0.25) !important;
    color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 2. LOAD MODEL & METADATA (CACHED)
# =========================================================
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"


@st.cache_resource
def load_artifacts():
    xgb_model = joblib.load(MODELS_DIR / "xgb_model.pkl") if (MODELS_DIR / "xgb_model.pkl").exists() else None
    rf_model = joblib.load(MODELS_DIR / "rf_model.pkl") if (MODELS_DIR / "rf_model.pkl").exists() else None
    metadata = joblib.load(MODELS_DIR / "metadata.pkl") if (MODELS_DIR / "metadata.pkl").exists() else {}
    return xgb_model, rf_model, metadata


xgb_model, rf_model, metadata = load_artifacts()
feature_names = metadata.get("feature_names", [])
defaults = metadata.get("medians") or metadata.get("defaults") or {}


def get_active_model(choice: str):
    if "XGBoost" in choice:
        return xgb_model, "XGBoost"
    return rf_model, "Random Forest"


def build_recommendations(prob: float, monthly_rev: float, monthly_min: float) -> list[str]:
    recs = []
    if prob >= 0.70:
        recs.append("🚨 **Prioritas Tinggi:** Hubungi pelanggan segera melalui tim retensi khusus.")
        recs.append("🎁 Tawarkan diskon tagihan sementara atau upgrade paket loyalitas.")
    elif prob >= 0.40:
        recs.append("⚠️ **Prioritas Sedang:** Kirim survei kepuasan singkat & penawaran bundling.")
    else:
        recs.append("✅ **Risiko Rendah:** Pertahankan kualitas layanan dan lakukan follow-up berkala.")

    if monthly_rev > 70:
        recs.append("💡 Tagihan bulanan di atas rata-rata: Pertimbangkan opsi paket yang lebih efisien.")
    if monthly_min < 150:
        recs.append("📉 Pemakaian menit rendah: Edukasi pelanggan terkait manfaat kuota/menit paket saat ini.")
    return recs


def make_gauge_chart(prob_pct: float, threshold_pct: float, title: str):
    color = "#F43F5E" if prob_pct >= max(threshold_pct, 70) else ("#F59E0B" if prob_pct >= threshold_pct else "#22D3EE")
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prob_pct,
        number={"suffix": "%", "font": {"size": 36, "color": "#F8FAFC"}},
        title={"text": title, "font": {"size": 14, "color": "#CBD5E1"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#64748B", "tickfont": {"color": "#94A3B8"}},
            "bar": {"color": color, "thickness": 0.28},
            "bgcolor": "#1E293B",
            "borderwidth": 0,
            "steps": [
                {"range": [0, threshold_pct], "color": "rgba(34, 211, 238, 0.12)"},
                {"range": [threshold_pct, 70], "color": "rgba(245, 158, 11, 0.15)"},
                {"range": [70, 100], "color": "rgba(244, 63, 94, 0.18)"},
            ],
            "threshold": {
                "line": {"color": "#FFFFFF", "width": 3},
                "thickness": 0.8,
                "value": threshold_pct,
            },
        },
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=260,
        margin=dict(l=20, r=20, t=40, b=10),
    )
    return fig


def get_feature_importance_df(model, cols: list[str], top_n: int = 10) -> pd.DataFrame | None:
    if model is None or not hasattr(model, "feature_importances_"):
        return None
    importances = model.feature_importances_
    names = cols if len(cols) == len(importances) else [f"Feature_{i}" for i in range(len(importances))]
    df_imp = pd.DataFrame({"Feature": names, "Importance": importances})
    return df_imp.sort_values("Importance", ascending=False).head(top_n).sort_values("Importance", ascending=True)


# =========================================================
# 3. SIDEBAR — KONFIGURASI MODEL & THRESHOLD DINAMIS
# =========================================================
with st.sidebar:
    st.markdown("### 🛡️ ChurnGuard AI")
    st.caption("Telecom Customer Retention Analytics")
    st.divider()

    st.markdown("#### ⚙️ Konfigurasi Prediksi")
    model_choice = st.radio(
        "Pilih Model:",
        ["XGBoost (Direkomendasikan)", "Random Forest"],
        index=0,
    )

    threshold = st.slider(
        "Threshold Risiko Churn",
        min_value=0.10,
        max_value=0.90,
        value=0.40,
        step=0.05,
        help="Geser untuk mengatur sensitivitas deteksi churn. Nilai lebih rendah menangkap lebih banyak pelanggan berisiko.",
    )
    st.info(f"Status **Churn** aktif jika probabilitas **≥ {threshold*100:.0f}%**")

    st.divider()
    st.markdown("#### 📊 Ringkasan Performa")
    st.markdown("""
    <div style="background:#111827; padding:12px; border-radius:10px; border:1px solid rgba(34,211,238,0.25); margin-bottom:8px;">
        <div style="font-size:0.75rem; color:#94A3B8;">Akurasi XGBoost</div>
        <div style="font-size:1.35rem; font-weight:800; color:#22D3EE;">72.01%</div>
        <div style="font-size:0.75rem; color:#34D399;">F1-Score: 0.2063</div>
    </div>
    <div style="background:#111827; padding:12px; border-radius:10px; border:1px solid rgba(99,102,241,0.25);">
        <div style="font-size:0.75rem; color:#94A3B8;">Akurasi Random Forest</div>
        <div style="font-size:1.35rem; font-weight:800; color:#A5B4FC;">71.67%</div>
        <div style="font-size:0.75rem; color:#CBD5E1;">F1-Score: 0.1408</div>
    </div>
    """, unsafe_allow_html=True)

active_model, active_model_name = get_active_model(model_choice)

# =========================================================
# 4. HERO BANNER & KPI CARDS
# =========================================================
st.markdown("""
<div class="hero-card">
    <h1 class="hero-title">🛡️ ChurnGuard AI</h1>
    <p class="hero-subtitle">
        Platform analitik retensi pelanggan telekomunikasi berbasis <b>XGBoost & Random Forest</b>
        dengan simulasi tunggal, <b>Batch Prediction CSV</b>, <b>Revenue at Risk</b>, dan integrasi <b>REST API</b>.
    </p>
    <div class="badge-row">
        <span class="glass-badge">Cell2Cell Dataset</span>
        <span class="glass-badge">51.047 Baris × 58 Kolom</span>
        <span class="glass-badge">Threshold Tuning</span>
        <span class="glass-badge">Flask REST API Ready</span>
    </div>
</div>
""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Model Aktif</div>
        <div class="kpi-value">{active_model_name}</div>
        <div class="kpi-sub">Siap digunakan</div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Akurasi XGBoost</div>
        <div class="kpi-value">72.01%</div>
        <div class="kpi-sub">F1-Score: 0.2063</div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Akurasi Random Forest</div>
        <div class="kpi-value">71.67%</div>
        <div class="kpi-sub">F1-Score: 0.1408</div>
    </div>
    """, unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Threshold Aktif</div>
        <div class="kpi-value">{threshold*100:.0f}%</div>
        <div class="kpi-sub">{len(feature_names) if feature_names else 56} Fitur Model</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# =========================================================
# 5. TABS UTAMA
# =========================================================
tab_sim, tab_batch, tab_model, tab_about = st.tabs([
    "🎯 Simulasi Prediksi",
    "📂 Batch Prediction (CSV)",
    "📈 Perbandingan & Feature Importance",
    "ℹ️ Tentang Proyek & API",
])

# ----------------- TAB 1: SIMULASI TUNGGAL -----------------
with tab_sim:
    st.subheader("Parameter Pelanggan")
    st.caption("Sesuaikan metrik utama di bawah ini. Fitur lainnya otomatis menggunakan nilai median/modus dari dataset Cell2Cell.")

    c1, c2, c3 = st.columns(3)
    with c1:
        monthly_rev = st.number_input("Tagihan Bulanan (USD)", min_value=0.0, max_value=1000.0, value=48.46, step=1.0)
    with c2:
        monthly_min = st.number_input("Menit Pemakaian / Bulan", min_value=0.0, max_value=10000.0, value=366.0, step=10.0)
    with c3:
        monthly_charge = st.number_input("Biaya Langganan Tetap (USD)", min_value=0.0, max_value=500.0, value=45.09, step=1.0)

    if st.button("🚀 Prediksi Risiko Churn", type="primary", use_container_width=False):
        if active_model is None:
            st.error(f"Model {active_model_name} tidak ditemukan di folder `{MODELS_DIR}`.")
        else:
            if feature_names:
                row = {col: defaults.get(col, 0) for col in feature_names}
            else:
                row = {}

            # Update parameter utama sesuai input
            if "MonthlyRevenue" in row or not feature_names:
                row["MonthlyRevenue"] = monthly_rev
            if "MonthlyMinutes" in row or not feature_names:
                row["MonthlyMinutes"] = monthly_min
            if "TotalRecurringCharge" in row:
                row["TotalRecurringCharge"] = monthly_charge
            elif "MonthlyCharge" in row or not feature_names:
                row["MonthlyCharge"] = monthly_charge

            X_input = pd.DataFrame([row], columns=feature_names) if feature_names else pd.DataFrame([row])

            try:
                probs = active_model.predict_proba(X_input)[0]
                churn_prob = float(probs[1]) if len(probs) > 1 else float(probs[0])
                churn_pct = churn_prob * 100
                is_churn = churn_prob >= threshold

                res_col1, res_col2 = st.columns([1.1, 1.2])
                with res_col1:
                    st.plotly_chart(
                        make_gauge_chart(churn_pct, threshold * 100, f"Probabilitas Churn ({active_model_name})"),
                        use_container_width=True,
                    )
                with res_col2:
                    st.markdown("#### Hasil Analisis Risiko")
                    if is_churn:
                        st.error(f"**Status: BERISIKO CHURN** ({churn_pct:.2f}% ≥ Threshold {threshold*100:.0f}%)")
                    else:
                        st.success(f"**Status: TIDAK CHURN / AMAN** ({churn_pct:.2f}% < Threshold {threshold*100:.0f}%)")

                    st.metric("Estimasi Revenue at Risk / Bulan", f"${monthly_rev:,.2f}" if is_churn else "$0.00")

                    recs = build_recommendations(churn_prob, monthly_rev, monthly_min)
                    rec_html = "<br>".join(recs)
                    st.markdown(f"""
                    <div class="rec-box">
                        <b>Rekomendasi Aksi Retensi:</b><br>{rec_html}
                    </div>
                    """, unsafe_allow_html=True)
            except Exception as exc:
                st.error(f"Gagal menjalankan prediksi: {exc}")

# ----------------- TAB 2: BATCH PREDICTION CSV -----------------
with tab_batch:
    st.subheader("Batch Prediction & Revenue at Risk")
    st.caption("Upload file CSV berisi daftar pelanggan (misalnya subset dari `cell2cellholdout.csv`) untuk memprediksi banyak pelanggan sekaligus.")

    uploaded_file = st.file_uploader("Upload File CSV Pelanggan", type=["csv"])

    if uploaded_file is not None and active_model is not None:
        try:
            with st.spinner("Menganalisis data pelanggan..."):
                df_raw = pd.read_csv(uploaded_file)
                st.write(f"File dimuat: **{len(df_raw):,} baris** × **{df_raw.shape[1]} kolom**")

                # Ambil urutan kolom persis dari model XGBoost / Random Forest
                if hasattr(active_model, "feature_names_in_"):
                    expected_cols = list(active_model.feature_names_in_)
                elif hasattr(active_model, "get_booster") and active_model.get_booster().feature_names:
                    expected_cols = list(active_model.get_booster().feature_names)
                elif feature_names:
                    expected_cols = list(feature_names)
                else:
                    expected_cols = [c for c in df_raw.columns if c not in ("CustomerID", "Churn")]

                # Pastikan CustomerID dan Churn tidak pernah ikut masuk
                expected_cols = [c for c in expected_cols if c not in ("CustomerID", "Churn")]

                # Susun X_batch persis sesuai urutan expected_cols
                X_batch = pd.DataFrame(index=df_raw.index)
                encoders = metadata.get("encoders") or metadata.get("label_encoders") or {}

                for col in expected_cols:
                    if col in df_raw.columns:
                        if col in encoders:
                            le = encoders[col]
                            X_batch[col] = (
                                df_raw[col]
                                .astype(str)
                                .map(lambda val: le.transform([val])[0] if val in le.classes_ else 0)
                            )
                        elif df_raw[col].dtype == "object" or str(df_raw[col].dtype) == "category":
                            X_batch[col] = df_raw[col].fillna("UNKNOWN").astype("category").cat.codes
                        else:
                            X_batch[col] = pd.to_numeric(df_raw[col], errors="coerce").fillna(defaults.get(col, 0))
                    else:
                        X_batch[col] = defaults.get(col, 0)

                probs_batch = active_model.predict_proba(X_batch)[:, 1]
                df_result = df_raw.copy()
                df_result["Churn_Probability"] = np.round(probs_batch * 100, 2)
                df_result["Prediction"] = np.where(probs_batch >= threshold, "Churn", "Tidak Churn")
                df_result["Risk_Level"] = np.where(
                    probs_batch >= max(threshold, 0.70),
                    "Tinggi",
                    np.where(probs_batch >= threshold, "Sedang", "Rendah"),
                )

                rev_col = "MonthlyRevenue" if "MonthlyRevenue" in df_result.columns else None
                total_churn = int((df_result["Prediction"] == "Churn").sum())
                churn_rate = (total_churn / len(df_result)) * 100 if len(df_result) else 0
                revenue_at_risk = (
                    float(df_result.loc[df_result["Prediction"] == "Churn", rev_col].fillna(0).sum())
                    if rev_col
                    else 0.0
                )

                b1, b2, b3 = st.columns(3)
                with b1:
                    st.metric("Total Pelanggan Dianalisis", f"{len(df_result):,}")
                with b2:
                    st.metric("Terdeteksi Berisiko Churn", f"{total_churn:,}", f"{churn_rate:.1f}% dari total")
                with b3:
                    st.metric(
                        "Revenue at Risk / Bulan",
                        f"${revenue_at_risk:,.2f}" if rev_col else "Kolom tidak ada",
                        help="Total MonthlyRevenue dari pelanggan yang diprediksi Churn",
                    )

                selected_risk = st.multiselect(
                    "Filter Level Risiko:",
                    ["Tinggi", "Sedang", "Rendah"],
                    default=["Tinggi", "Sedang", "Rendah"],
                )
                df_filtered = df_result[df_result["Risk_Level"].isin(selected_risk)]
                st.dataframe(df_filtered.head(100), use_container_width=True)

                csv_bytes = df_filtered.to_csv(index=False).encode("utf-8")
                st.download_button(
                    label="⬇️ Download Hasil Prediksi (.CSV)",
                    data=csv_bytes,
                    file_name=f"churnguard_predictions_{active_model_name.lower().replace(' ', '_')}.csv",
                    mime="text/csv",
                    type="primary",
                )
        except Exception as exc:
            st.error(f"Gagal memproses file CSV: {exc}")
    else:
        st.info("Silakan upload file `.csv` untuk memulai analisis batch. Jika file belum memiliki semua 56 kolom, kolom yang kurang otomatis diisi dengan nilai median/modus.")


# ----------------- TAB 3: PERBANDINGAN & FEATURE IMPORTANCE -----------------
with tab_model:
    st.subheader(f"Top 10 Fitur Paling Berpengaruh ({active_model_name})")
    df_imp = get_feature_importance_df(active_model, feature_names, top_n=10)

    if df_imp is not None:
        fig_imp = px.bar(
            df_imp,
            x="Importance",
            y="Feature",
            orientation="h",
            color="Importance",
            color_continuous_scale=["#4F46E5", "#22D3EE"],
            title=f"Feature Importance — {active_model_name}",
        )
        fig_imp.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15, 23, 42, 0.5)",
            font=dict(color="#E2E8F0"),
            coloraxis_showscale=False,
            height=420,
            margin=dict(l=20, r=20, t=50, b=20),
        )
        st.plotly_chart(fig_imp, use_container_width=True)
    else:
        st.warning("Model aktif tidak menyediakan atribut `feature_importances_`.")

    st.divider()
    st.subheader("Perbandingan Metrik Evaluasi")
    comp_df = pd.DataFrame({
        "Model": ["XGBoost", "Random Forest"],
        "Accuracy (%)": [72.01, 71.67],
        "F1-Score": [0.2063, 0.1408],
    })
    st.dataframe(comp_df, use_container_width=True, hide_index=True)

# ----------------- TAB 4: TENTANG PROYEK & REST API -----------------
with tab_about:
    st.subheader("Arsitektur Proyek ChurnGuard AI")
    st.markdown("""
    - **Dataset:** Cell2Cell Telecom Churn (`51.047 baris × 58 kolom`)
    - **Model Machine Learning:** Perbandingan **XGBoost** (`72.01%`) vs **Random Forest** (`71.67%`)
    - **Frontend Dashboard:** Streamlit + Plotly (Tema Dark Cyber-Telemetry)
    - **Backend REST API:** Flask (`api/app.py`) dengan endpoint:
      - `GET /health` — Cek status server dan kesiapan model
      - `POST /api/predict` — Prediksi churn pelanggan dalam format JSON
    """)

    st.code(
        'Invoke-RestMethod -Uri "http://localhost:5000/api/predict" -Method Post '
        '-ContentType "application/json" '
        '-Body \'{"model":"xgboost","threshold":0.4,"features":{"MonthlyRevenue":85.5,"MonthlyMinutes":120,"MonthlyCharge":60.0}}\'',
        language="powershell",
    )
