import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="UPI Fraud Detection", layout="wide")

# 🎨 Custom styling (PhonePe-like)
st.markdown("""
    <style>
    .stButton>button {
        background-color: #5f259f;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("💳 UPI Fraud Detection System")
st.markdown("Check whether a transaction is **Safe or Fraudulent**")

# Sidebar
st.sidebar.header("📌 Instructions")
st.sidebar.write("Fill transaction details and click **Check Transaction**")

# ---------------- INPUT SECTION ---------------- #

st.subheader("💳 Transaction Details")

col1, col2 = st.columns(2)

amount = col1.number_input("💰 Amount (₹)", value=100.0)
time = col2.slider("⏰ Time (seconds)", 0, 86400, 3600)

col3, col4 = st.columns(2)

merchant = col3.selectbox(
    "🏪 Merchant Type",
    ["Grocery", "Electronics", "Travel", "Food", "Others"]
)

location = col4.selectbox(
    "📍 Location",
    ["Pune", "Mumbai", "Delhi", "Bangalore", "Other"]
)

# ---------------- FEATURE CONVERSION ---------------- #

features = [0.0] * 28

features[0] = amount / 1000
features[1] = time / 10000

merchant_map = {
    "Grocery": 0.1,
    "Electronics": 0.5,
    "Travel": 0.8,
    "Food": 0.2,
    "Others": 0.3
}
features[2] = merchant_map[merchant]

location_map = {
    "Pune": 0.1,
    "Mumbai": 0.3,
    "Delhi": 0.5,
    "Bangalore": 0.2,
    "Other": 0.4
}
features[3] = location_map[location]

data = [time] + features + [amount]

# ---------------- PREDICTION ---------------- #

if st.button("🔍 Check Transaction"):

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={"data": data}
        )

        result = response.json()

        st.subheader("📊 Analysis Result")

        # Result display
        if result["fraud"] == 1:
            st.error("🚨 Fraudulent Transaction Detected!")
        else:
            st.success("✅ Safe Transaction")

        # Metrics
        col1, col2 = st.columns(2)
        col1.metric("Status", result["message"])
        col2.metric("Confidence", f"{result['confidence']:.2f}")

        # Big Score
        st.subheader("🔢 Fraud Risk Score")
        st.write(f"### {result['confidence']*100:.1f}%")

        # Risk Level
        st.subheader("🚦 Risk Level")

        if result["confidence"] > 0.8:
            st.error("🔴 HIGH RISK")
        elif result["confidence"] > 0.5:
            st.warning("🟠 MEDIUM RISK")
        else:
            st.success("🟢 LOW RISK")

        # Progress bar
        st.subheader("Confidence Level")
        st.progress(result["confidence"])

        # Chart
        chart_data = pd.DataFrame({
            "Type": ["Safe", "Fraud"],
            "Probability": [1 - result["confidence"], result["confidence"]]
        })

        st.subheader("📊 Prediction Breakdown")
        st.bar_chart(chart_data.set_index("Type"))

    except Exception as e:
        st.warning("⚠️ Something went wrong")
        st.write(e)