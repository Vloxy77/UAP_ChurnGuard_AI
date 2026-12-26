import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.graph_objects as go

# ------------------------------------------------------------------------------
# 1. Konfigurasi Halaman
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="ChurnGuard AI | Cyber-Telemetry Command Center",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------------------------
# 2. Custom CSS — Dark Cyber-Telemetry / Command Center
# ------------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* Background Utama & Header */
    .stApp {
        background: radial-gradient(circle at 15% 10%, rgba(99, 102, 241, 0.10), transparent 35%),
                    radial-gradient(circle at 85% 20%, rgba(34, 211, 238, 0.08), transparent 35%),
                    #0B1120 !important;
        color: #E2E8F0 !important;
    }
    [data-testid="stHeader"] {
        background: rgba(11, 17, 32, 0.75) !important;
        backdrop-filter: blur(12px);
    }

    /* Sidebar Glassmorphic */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(17, 24, 39, 0.96) 0%, rgba(11, 17, 32, 0.98) 100%) !important;
        border-right: 1px solid rgba(99, 102, 241, 0.25) !important;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4 {
        color: #E2E8F0 !important;
    }
    [data-testid="stCaptionContainer"] * {
        color: #94A3B8 !important;
    }

    /* Override Kontras Metric & Delta Badge di Sidebar */
    [data-testid="stMetric"] {
        background: rgba(17, 24, 39, 0.75);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 0.75rem 0.9rem;
        margin-bottom: 0.5rem;
        backdrop-filter: blur(12px);
    }
    [data-testid="stMetricLabel"] * {
        color: #94A3B8 !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    [data-testid="stMetricValue"] * {
        color: #F8FAFC !important;
        font-size: 1.55rem !important;
        font-weight: 800 !important;
    }
    [data-testid="stMetricDelta"] {
        background: rgba(34, 211, 238, 0.14) !important;
        border: 1px solid rgba(34, 211, 238, 0.4) !important;
        border-radius: 999px !important;
        padding: 0.18rem 0.6rem !important;
        width: fit-content !important;
        margin-top: 0.25rem !important;
    }
    [data-testid="stMetricDelta"] * {
        color: #67E8F9 !important;
        fill: #67E8F9 !important;
        font-weight: 600 !important;
        font-size: 0.75rem !important;
    }

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, rgba(17, 24, 39, 0.92) 0%, rgba(30, 27, 75, 0.88) 55%, rgba(15, 23, 42, 0.95) 100%);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(99, 102, 241, 0.35);
        border-radius: 18px;
        padding: 1.8rem 2rem;
        margin-bottom: 1.4rem;
        box-shadow: 0 0 32px rgba(99, 102, 241, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }
    .hero-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        color: #22D3EE;
        margin-bottom: 0.45rem;
    }
    .hero-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #22D3EE;
        box-shadow: 0 0 10px #22D3EE;
        display: inline-block;
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0 0 0.4rem 0;
        letter-spacing: -0.02em;
    }
    .hero-subtitle {
        font-size: 0.95rem;
        color: #94A3B8;
        margin: 0;
        line-height: 1.55;
    }
    .badge-row {
        margin-top: 1.05rem;
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
    }
    .cyber-badge {
        display: inline-block;
        padding: 0.28rem 0.75rem;
        font-size: 0.74rem;
        font-weight: 600;
        border-radius: 999px;
        background: rgba(99, 102, 241, 0.15);
        color: #C7D2FE;
        border: 1px solid rgba(99, 102, 241, 0.35);
    }
    .cyber-badge-cyan {
        background: rgba(34, 211, 238, 0.12);
        color: #67E8F9;
        border: 1px solid rgba(34, 211, 238, 0.35);
    }

    /* Glassmorphic KPI Cards + Hover Glow */
    .kpi-card {
        background: rgba(17, 24, 39, 0.78);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 14px;
        padding: 1.15rem 1.3rem;
        margin-bottom: 1rem;
        transition: all 0.25s ease;
    }
    .kpi-card:hover {
        border-color: rgba(34, 211, 238, 0.6);
        box-shadow: 0 0 22px rgba(34, 211, 238, 0.18);
        transform: translateY(-2px);
    }
    .kpi-label {
        font-size: 0.72rem;
        font-weight: 700;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.35rem;
    }
    .kpi-value {
        font-size: 1.75rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .kpi-value-cyan {
        color: #22D3EE;
        text-shadow: 0 0 18px rgba(34, 211, 238, 0.35);
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #64748B;
        margin-top: 0.25rem;
    }

    /* Form Container */
    [data-testid="stForm"] {
        background: rgba(17, 24, 39, 0.72) !important;
        backdrop-filter: blur(12px);
        border: 1px solid rgba(99, 102, 241, 0.25) !important;
        border-radius: 16px !important;
        padding: 1.4rem !important;
    }

    /* Override Semua Input (Number Input, Selectbox, Radio) */
    label, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
        color: #E2E8F0 !important;
    }
    div[data-baseweb="input"],
    div[data-baseweb="select"] > div {
        background-color: #0F172A !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        border-radius: 10px !important;
        color: #F8FAFC !important;
    }
    div[data-baseweb="input"]:focus-within,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #22D3EE !important;
        box-shadow: 0 0 0 1px rgba(34, 211, 238, 0.4) !important;
    }
    div[data-baseweb="input"] input,
    div[data-baseweb="select"] span {
        color: #F8FAFC !important;
        -webkit-text-fill-color: #F8FAFC !important;
    }
    div[data-baseweb="input"] button {
        background-color: rgba(99, 102, 241, 0.16) !important;
        color: #E2E8F0 !important;
        border-left: 1px solid rgba(99, 102, 241, 0.2) !important;
    }
    div[data-baseweb="input"] button:hover {
        background-color: rgba(34, 211, 238, 0.22) !important;
    }
    [data-testid="stRadio"] > div {
        gap: 0.35rem;
    }
    [data-testid="stRadio"] label {
        color: #CBD5E1 !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        border-bottom: 1px solid rgba(99, 102, 241, 0.22);
        padding-bottom: 0.15rem;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        color: #94A3B8 !important;
        border-radius: 10px 10px 0 0 !important;
        padding: 0.65rem 1.2rem !important;
        font-weight: 600 !important;
        border: 1px solid transparent !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #E2E8F0 !important;
        background: rgba(99, 102, 241, 0.08) !important;
    }
    .stTabs [aria-selected="true"] {
        color: #22D3EE !important;
        background: rgba(34, 211, 238, 0.08) !important;
        border: 1px solid rgba(34, 211, 238, 0.3) !important;
        border-bottom: none !important;
    }

    /* Tombol Submit */
    div.stFormSubmitButton > button {
        background: linear-gradient(90deg, #4F46E5 0%, #6366F1 55%, #06B6D4 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.72rem 1.4rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.02em;
        box-shadow: 0 0 20px rgba(99, 102, 241, 0.35) !important;
        transition: all 0.25s ease !important;
    }
    div.stFormSubmitButton > button:hover {
        box-shadow: 0 0 28px rgba(34, 211, 238, 0.5) !important;
        transform: translateY(-1px);
    }
    div.stFormSubmitButton > button * {
        color: #FFFFFF !important;
    }

    /* Result Cards & Status Badges */
    .result-shell {
        background: rgba(17, 24, 39, 0.82);
        backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 1.35rem 1.5rem;
        border: 1px solid rgba(99, 102, 241, 0.28);
        transition: all 0.25s ease;
    }
    .result-shell-risk {
        border-color: rgba(244, 63, 94, 0.5);
        box-shadow: 0 0 24px rgba(244, 63, 94, 0.14);
    }
    .result-shell-safe {
        border-color: rgba(34, 211, 238, 0.45);
        box-shadow: 0 0 24px rgba(34, 211, 238, 0.12);
    }
    .status-pill-risk {
        display: inline-block;
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        background: rgba(244, 63, 94, 0.16);
        color: #FB7185;
        border: 1px solid rgba(244, 63, 94, 0.55);
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        margin-bottom: 0.6rem;
    }
    .status-pill-safe {
        display: inline-block;
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        background: rgba(34, 211, 238, 0.14);
        color: #67E8F9;
        border: 1px solid rgba(34, 211, 238, 0.5);
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        margin-bottom: 0.6rem;
    }
    .result-rec {
        color: #94A3B8;
        font-size: 0.86rem;
        margin-top: 0.5rem;
        line-height: 1.5;
    }

    /* Info Box */
    [data-testid="stAlert"] {
        background: rgba(17, 24, 39, 0.82) !important;
        border: 1px solid rgba(99, 102, 241, 0.35) !important;
        border-radius: 12px !important;
        color: #E2E8F0 !important;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        overflow: hidden;
    }

    hr {
        border-color: rgba(99, 102, 241, 0.2) !important;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 3. Path & Load Aset
# ------------------------------------------------------------------------------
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

xgb_row = results_df[results_df["Model"] == "XGBoost"].iloc[0]
rf_row = results_df[results_df["Model"] == "Random Forest"].iloc[0]

# ------------------------------------------------------------------------------
# 4. Fungsi Helper Plotly Gauge Chart
# ------------------------------------------------------------------------------
def make_gauge_chart(prob_pct: float, title: str):
    is_risk = prob_pct >= 50.0
    bar_color = "#F43F5E" if is_risk else "#22D3EE"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prob_pct,
        number={"suffix": "%", "font": {"size": 34, "color": "#F8FAFC", "family": "Plus Jakarta Sans"}},
        title={"text": title, "font": {"size": 14, "color": "#94A3B8", "family": "Plus Jakarta Sans"}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#475569", "tickfont": {"color": "#64748B", "size": 10}},
            "bar": {"color": bar_color, "thickness": 0.28},
            "bgcolor": "rgba(15, 23, 42, 0.9)",
            "borderwidth": 1,
            "bordercolor": "rgba(99, 102, 241, 0.25)",
            "steps": [
                {"range": [0, 40], "color": "rgba(34, 211, 238, 0.12)"},
                {"range": [40, 65], "color": "rgba(245, 158, 11, 0.14)"},
                {"range": [65, 100], "color": "rgba(244, 63, 94, 0.18)"},
            ],
            "threshold": {
                "line": {"color": "#F43F5E", "width": 3},
                "thickness": 0.78,
                "value": 50
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=42, b=10),
        height=230
    )
    return fig

# ------------------------------------------------------------------------------
# 5. Sidebar Command Center
# ------------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 📡 ChurnGuard AI")
    st.caption("Telecom Cyber-Telemetry Command Center")
    st.divider()

    st.markdown("**KONFIGURASI MODEL**")
    model_choice = st.radio(
        "Pilih Engine Prediksi:",
        ["XGBoost (Direkomendasikan)", "Random Forest", "Bandingkan Keduanya"],
        index=0
    )

    st.divider()
    st.markdown("**RINGKASAN PERFORMA**")
    acc_diff = (xgb_row["Accuracy"] - rf_row["Accuracy"]) * 100
    st.metric(
        "Akurasi XGBoost",
        f"{xgb_row['Accuracy']*100:.2f}%",
        delta=f"+{acc_diff:.2f}% vs RF"
    )
    st.metric("Akurasi Random Forest", f"{rf_row['Accuracy']*100:.2f}%")

    st.divider()
    st.caption("UAP Pembelajaran Mesin • Informatika UMM")
    st.caption("Ahmad Ramadhan • 202510370110112")

# ------------------------------------------------------------------------------
# 6. Hero Banner
# ------------------------------------------------------------------------------
st.markdown("""
<div class="hero-banner">
    <div class="hero-eyebrow"><span class="hero-dot"></span> TELEMETRY SYSTEM ONLINE</div>
    <div class="hero-title">📡 ChurnGuard AI Command Center</div>
    <p class="hero-subtitle">
        Sistem analitik prediktif berbasis machine learning untuk mendeteksi risiko pelanggan telekomunikasi
        berhenti berlangganan (<i>customer churn</i>) menggunakan perbandingan <b>Random Forest</b> dan <b>XGBoost</b>.
    </p>
    <div class="badge-row">
        <span class="cyber-badge cyber-badge-cyan">XGBoost Active</span>
        <span class="cyber-badge">Cell2Cell Dataset</span>
        <span class="cyber-badge">51.047 Baris × 58 Kolom</span>
        <span class="cyber-badge">UAP Pembelajaran Mesin</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 7. Baris KPI Utama (Glassmorphism + Hover Glow)
# ------------------------------------------------------------------------------
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-label">Model Terbaik</div>
        <div class="kpi-value kpi-value-cyan">XGBoost</div>
        <div class="kpi-sub">Unggul di seluruh metrik evaluasi</div>
    </div>""", unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Akurasi XGBoost</div>
        <div class="kpi-value kpi-value-cyan">{xgb_row['Accuracy']*100:.2f}%</div>
        <div class="kpi-sub">F1-Score: {xgb_row['F1-Score']:.4f}</div>
    </div>""", unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Akurasi Random Forest</div>
        <div class="kpi-value">{rf_row['Accuracy']*100:.2f}%</div>
        <div class="kpi-sub">F1-Score: {rf_row['F1-Score']:.4f}</div>
    </div>""", unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Fitur Model</div>
        <div class="kpi-value">{len(feature_names)}</div>
        <div class="kpi-sub">Data uji: 10.210 pelanggan</div>
    </div>""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 8. Tabs Utama
# ------------------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["🔮 Simulasi Prediksi", "📊 Perbandingan Model", "ℹ️ Tentang Proyek"])

with tab1:
    st.markdown("#### Parameter Telemetri Pelanggan")
    st.caption("Atur parameter utama di bawah ini. Fitur lain otomatis terisi menggunakan nilai median/modus dataset Cell2Cell.")

    with st.form("churn_form"):
        col1, col2, col3 = st.columns(3)
        user_inputs = {}
        key_features = [
            ("MonthlyRevenue", "Tagihan Bulanan (USD)", 0.0, 500.0),
            ("MonthlyMinutes", "Menit Pemakaian / Bulan", 0.0, 5000.0),
            ("TotalRecurringCharge", "Biaya Langganan Tetap (USD)", 0.0, 300.0),
            ("MonthsInService", "Lama Berlangganan (Bulan)", 0.0, 100.0),
            ("CustomerCareCalls", "Jumlah Telepon CS", 0.0, 100.0),
            ("DroppedCalls", "Jumlah Panggilan Terputus", 0.0, 100.0),
            ("OverageMinutes", "Menit Melebihi Kuota", 0.0, 2000.0),
            ("AgeHH1", "Usia Pelanggan (HH1)", 0.0, 100.0),
            ("IncomeGroup", "Kelompok Pendapatan (0–9)", 0.0, 9.0),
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

        st.markdown("")
        submitted = st.form_submit_button("⚡ Jalankan Prediksi Risiko Churn", use_container_width=True)

    if submitted:
        row = {}
        for col in feature_names:
            if col in user_inputs:
                row[col] = user_inputs[col]
            elif col in num_cols:
                row[col] = float(defaults.get(col, 0.0))
            else:
                val = str(defaults.get(col, encoders[col].classes_[0]))
                le = encoders[col]
                row[col] = int(le.transform([val])[0]) if val in le.classes_ else 0

        input_df = pd.DataFrame([row])[feature_names]

        st.markdown("#### Hasil Analisis Prediktif")

        def render_result(name, model, container):
            pred = model.predict(input_df)[0]
            proba = model.predict_proba(input_df)[0]
            churn_prob = float(proba[1] * 100)
            is_risk = (pred == 1) or (churn_prob >= 50.0)

            with container:
                shell_cls = "result-shell result-shell-risk" if is_risk else "result-shell result-shell-safe"
                pill_cls = "status-pill-risk" if is_risk else "status-pill-safe"
                pill_text = "⚠️ RISIKO TINGGI (CHURN)" if is_risk else "✅ AMAN (TIDAK CHURN)"
                rec_text = (
                    "Segera lakukan intervensi retensi: tawarkan diskon tagihan, evaluasi kualitas jaringan, atau hubungkan dengan tim VIP."
                    if is_risk else
                    "Pelanggan cenderung loyal. Pertahankan kualitas layanan dan tawarkan program loyalitas reguler."
                )

                st.markdown(f"""
                <div class="{shell_cls}">
                    <span class="{pill_cls}">{name} • {pill_text}</span>
                    <div class="result-rec"><b>Rekomendasi:</b> {rec_text}</div>
                </div>
                """, unsafe_allow_html=True)

                st.plotly_chart(
                    make_gauge_chart(churn_prob, f"Probabilitas Churn — {name}"),
                    use_container_width=True,
                    config={"displayModeBar": False}
                )

        if model_choice == "XGBoost (Direkomendasikan)":
            render_result("XGBoost", xgb_model, st.container())
        elif model_choice == "Random Forest":
            render_result("Random Forest", rf_model, st.container())
        else:
            c1, c2 = st.columns(2)
            render_result("XGBoost", xgb_model, c1)
            render_result("Random Forest", rf_model, c2)

with tab2:
    st.markdown("#### Evaluasi & Komparasi Model")
    st.dataframe(
        results_df.style.format({
            "Accuracy": "{:.4f}",
            "Precision": "{:.4f}",
            "Recall": "{:.4f}",
            "F1-Score": "{:.4f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    metrics = ["Accuracy", "Precision", "Recall", "F1-Score"]
    rf_vals = rf_row[metrics].values.astype(float)
    xgb_vals = xgb_row[metrics].values.astype(float)

    fig_cmp = go.Figure()
    fig_cmp.add_trace(go.Bar(
        name="Random Forest",
        x=metrics,
        y=rf_vals,
        marker_color="#6366F1",
        text=[f"{v:.2%}" if v > 0.5 else f"{v:.3f}" for v in rf_vals],
        textposition="outside",
        textfont={"color": "#C7D2FE", "size": 12}
    ))
    fig_cmp.add_trace(go.Bar(
        name="XGBoost",
        x=metrics,
        y=xgb_vals,
        marker_color="#22D3EE",
        text=[f"{v:.2%}" if v > 0.5 else f"{v:.3f}" for v in xgb_vals],
        textposition="outside",
        textfont={"color": "#67E8F9", "size": 12}
    ))
    fig_cmp.update_layout(
        barmode="group",
        paper_bgcolor="rgba(17, 24, 39, 0.72)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#E2E8F0", "family": "Plus Jakarta Sans"},
        title={"text": "Perbandingan Performa: Random Forest vs XGBoost", "font": {"size": 15, "color": "#F8FAFC"}},
        yaxis=dict(range=[0, 0.92], gridcolor="rgba(148, 163, 184, 0.14)", title="Skor"),
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=30, r=30, t=60, b=30),
        height=390
    )
    st.plotly_chart(fig_cmp, use_container_width=True, config={"displayModeBar": False})

    st.info(
        "**Analisis Performa:** Model **XGBoost** unggul pada seluruh metrik dibandingkan **Random Forest** "
        f"(Accuracy {xgb_row['Accuracy']*100:.2f}% vs {rf_row['Accuracy']*100:.2f}%, "
        f"F1-Score {xgb_row['F1-Score']:.4f} vs {rf_row['F1-Score']:.4f}). "
        "Nilai *Recall* yang masih rendah merupakan karakteristik umum pada dataset *churn* yang tidak seimbang (*imbalanced class*)."
    )

with tab3:
    st.markdown("#### Spesifikasi & Identitas Proyek")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="kpi-card">
            <div class="kpi-label">Pengembang</div>
            <div style="color:#E2E8F0; font-size:0.95rem; line-height:1.8;">
                <b>Nama:</b> Ahmad Ramadhan<br>
                <b>NIM:</b> 202510370110112<br>
                <b>Program Studi:</b> Informatika<br>
                <b>Institusi:</b> Universitas Muhammadiyah Malang
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col_b:
        st.markdown("""
        <div class="kpi-card">
            <div class="kpi-label">Arsitektur Teknis</div>
            <div style="color:#E2E8F0; font-size:0.95rem; line-height:1.8;">
                <b>Tema UAP:</b> Technology (Tabular)<br>
                <b>Dataset:</b> Cell2Cell Telecom Churn (51.047 × 58)<br>
                <b>Model:</b> Random Forest & XGBoost Classifier<br>
                <b>Repo:</b> <a href="https://github.com/Vloxy77/UAP_ChurnGuard_AI" style="color:#22D3EE; text-decoration:none;">Vloxy77/UAP_ChurnGuard_AI</a>
            </div>
        </div>
        """, unsafe_allow_html=True)
