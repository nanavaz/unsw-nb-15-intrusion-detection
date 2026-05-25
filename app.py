import streamlit as st
import pickle
import pandas as pd
import os

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="IoT Intrusion Detection",
    page_icon="🛡️",
    layout="wide"
)

# ================= PREMIUM STYLING =================
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(120deg, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Titles */
.main-title {
    font-size: 52px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: #cfd8dc;
    margin-bottom: 30px;
}

/* Glass cards */
.card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    padding: 30px;
    border-radius: 18px;
    text-align: center;
    transition: 0.3s;
    box-shadow: 0 6px 30px rgba(0,0,0,0.3);
}

.card:hover {
    transform: translateY(-5px);
}

.card-title {
    font-size: 18px;
    color: #90caf9;
}

.card-value {
    font-size: 30px;
    font-weight: bold;
}

/* Section titles */
.section-title {
    font-size: 32px;
    font-weight: bold;
    margin-top: 20px;
}

/* Footer */
.footer {
    text-align: center;
    color: #b0bec5;
    margin-top: 50px;
}

</style>
""", unsafe_allow_html=True)

# ================= MODEL LOAD =================
MODEL_PATH = "models/mlp_multi.pkl"

if not os.path.exists(MODEL_PATH):
    st.error("Model file missing. Put mlp_multi.pkl inside models folder.")
    st.stop()

model = pickle.load(open(MODEL_PATH, "rb"))
EXPECTED_FEATURES = model.n_features_in_

# ================= SIDEBAR =================
st.sidebar.title("🧭 Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Dashboard", "Traffic Detection", "Model Analytics", "About"]
)

# ================= DASHBOARD =================
if page == "Dashboard":
    st.markdown('<div class="main-title">🛡️ IoT Intrusion Detection System</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Machine Learning based IDS using UNSW-NB15 Dataset</div>', unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;">Developed by <b>Mohamed Navas N</b></div>', unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown("""
    <div class="card">
        <div class="card-title">Dataset</div>
        <div class="card-value">UNSW-NB15</div>
    </div>
    """, unsafe_allow_html=True)

    col2.markdown("""
    <div class="card">
        <div class="card-title">Model</div>
        <div class="card-value">MLP</div>
    </div>
    """, unsafe_allow_html=True)

    col3.markdown("""
    <div class="card">
        <div class="card-title">Attack Classes</div>
        <div class="card-value">8 Types</div>
    </div>
    """, unsafe_allow_html=True)

    col4.markdown("""
    <div class="card">
        <div class="card-title">System Type</div>
        <div class="card-value">Multi-Class IDS</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown('<div class="section-title">System Overview</div>', unsafe_allow_html=True)
    st.info("""
This system analyzes IoT network traffic and classifies it as **Normal** or **Attack** using
machine learning models trained on the UNSW-NB15 dataset.
""")

    st.markdown('<div class="section-title">Key Features</div>', unsafe_allow_html=True)

    f1, f2, f3 = st.columns(3)

    f1.markdown("""
    <div class="card">
        <h3>Real-time Detection</h3>
        <p>Predicts malicious traffic using trained ML models.</p>
    </div>
    """, unsafe_allow_html=True)

    f2.markdown("""
    <div class="card">
        <h3>Multi-Class Classification</h3>
        <p>Detects multiple attack categories.</p>
    </div>
    """, unsafe_allow_html=True)

    f3.markdown("""
    <div class="card">
        <h3>Visual Analytics</h3>
        <p>Graphical traffic summary and metrics.</p>
    </div>
    """, unsafe_allow_html=True)

# ================= TRAFFIC DETECTION =================
elif page == "Traffic Detection":
    st.markdown('<div class="section-title">🔍 Network Traffic Detection</div>', unsafe_allow_html=True)

    uploaded = st.file_uploader(
        f"Upload CSV with {EXPECTED_FEATURES} feature columns",
        type=["csv"]
    )

    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
            st.write("### Preview", df.head())

            if df.shape[1] != EXPECTED_FEATURES:
                st.warning(f"CSV must contain exactly {EXPECTED_FEATURES} columns.")
            else:
                if st.button("🚀 Detect Traffic"):
                    preds = model.predict(df)
                    df["Prediction"] = [
                        "Normal" if x == 0 else "Attack"
                        for x in preds
                    ]

                    st.success("Detection Completed")
                    st.dataframe(df)

                    normal = (df["Prediction"] == "Normal").sum()
                    attack = len(df) - normal

                    col1, col2 = st.columns(2)
                    col1.metric("Normal Traffic", normal)
                    col2.metric("Attack Traffic", attack)

                    chart_df = pd.DataFrame(
                        {"Count": [normal, attack]},
                        index=["Normal", "Attack"]
                    )
                    st.bar_chart(chart_df)

        except:
            st.error("Invalid CSV format")

# ================= MODEL ANALYTICS =================
elif page == "Model Analytics":
    st.markdown('<div class="section-title">📊 Model Performance</div>', unsafe_allow_html=True)

    performance = {
        "Decision Tree": 97.19,
        "KNN": 97.36,
        "SVM": 97.59,
        "Logistic Regression": 97.58,
        "MLP": 97.54,
        "Random Forest": 97.31
    }

    perf_df = pd.DataFrame(
        list(performance.items()),
        columns=["Model", "Accuracy (%)"]
    )

    st.dataframe(perf_df)
    st.bar_chart(perf_df.set_index("Model"))

# ================= ABOUT =================
elif page == "About":
    st.markdown('<div class="section-title">ℹ️ About the Project</div>', unsafe_allow_html=True)

    st.markdown("""
### IoT Intrusion Detection System

This project uses machine learning to detect malicious network traffic
in IoT environments using the UNSW-NB15 dataset.

### Workflow
1. Data preprocessing
2. Feature extraction
3. Model training
4. Intrusion detection

### Models Used
- Decision Tree
- KNN
- SVM
- Logistic Regression
- MLP
- Random Forest

### Developed By
**Mohamed Navas N**
""")

st.markdown('<div class="footer">© 2026 Mohamed Navas N</div>', unsafe_allow_html=True)