import joblib
import streamlit as st
import numpy as np

# ---------- Page setup ----------
st.set_page_config(
    page_title="Diamond Price Predictor",
    page_icon="💎",
    layout="centered",
)

# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(160deg, #0b0c2a 0%, #1b1464 45%, #3a1c71 100%);
    }
    .block-container { padding-top: 2rem; max-width: 820px; }

    .hero {
        text-align: center;
        padding: 1.6rem 1rem;
        border-radius: 22px;
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 255, 255, 0.18);
        backdrop-filter: blur(8px);
        margin-bottom: 1.4rem;
    }
    .hero h1 { color: #ffffff; font-size: 2.3rem; margin: 0; }
    .hero p  { color: #c9c3ff; margin: 0.4rem 0 0 0; font-size: 1.05rem; }

    .section-title {
        color: #b8a9ff;
        font-weight: 700;
        font-size: 1.1rem;
        margin: 0.8rem 0 0.2rem 0;
    }
    label, .stSelectbox label, .stNumberInput label { color: #efeaff !important; }

    div.stButton > button {
        width: 100%;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: white;
        background: linear-gradient(90deg, #8e2de2, #4a00e0);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(142, 45, 226, 0.55);
        color: white;
    }

    .result-card {
        text-align: center;
        padding: 1.8rem 1rem;
        border-radius: 22px;
        margin-top: 1.4rem;
        background: rgba(255, 255, 255, 0.10);
        border: 1px solid rgba(255, 255, 255, 0.28);
    }
    .result-emoji { font-size: 4rem; }
    .result-label { color: #c9c3ff; font-size: 1rem; margin-top: 0.2rem; }
    .result-price { color: #ffffff; font-size: 2.8rem; font-weight: 800; margin: 0.2rem 0; }
    .chips { margin-top: 0.8rem; }
    .chip {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        border-radius: 999px;
        background: rgba(184, 169, 255, 0.18);
        border: 1px solid rgba(184, 169, 255, 0.4);
        color: #efeaff;
        font-size: 0.9rem;
    }
    .note { color: #a79fe0; font-size: 0.85rem; margin-top: 0.9rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Load model ----------
model = joblib.load("Diamonds_price_predict.pkl")

# Same orders used while training (OrdinalEncoder)
cut_order = ["Fair", "Good", "Very Good", "Premium", "Ideal"]
color_order = ["J", "I", "H", "G", "F", "E", "D"]
clarity_order = ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"]

# ---------- Header ----------
st.markdown(
    """
    <div class="hero">
        <h1>💎 Diamond Price Predictor</h1>
        <p>Enter the diamond details and get an estimated price instantly.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Quality inputs ----------
st.markdown('<div class="section-title">✨ Quality</div>',
            unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    cut = st.selectbox("Cut", cut_order, index=4)
with c2:
    color = st.selectbox("Color (J = worst, D = best)", color_order, index=3)
with c3:
    clarity = st.selectbox("Clarity", clarity_order, index=2)

# ---------- Size inputs ----------
st.markdown('<div class="section-title">📏 Size & Proportions</div>',
            unsafe_allow_html=True)
c4, c5 = st.columns(2)
with c4:
    carat = st.number_input(
        "Carat", min_value=0.2, max_value=5.0, value=0.7, step=0.01
    )
    depth = st.number_input(
        "Depth (%)", min_value=43.0, max_value=79.0, value=61.8, step=0.1
    )
    table = st.number_input(
        "Table (%)", min_value=43.0, max_value=95.0, value=57.0, step=0.1
    )
with c5:
    x = st.number_input(
        "Length x (mm)", min_value=3.0, max_value=11.0, value=5.7, step=0.01
    )
    y = st.number_input(
        "Width y (mm)", min_value=3.0, max_value=11.0, value=5.7, step=0.01
    )
    z = st.number_input(
        "Height z (mm)", min_value=2.0, max_value=7.0, value=3.5, step=0.01
    )

st.write("")

# ---------- Prediction ----------
if st.button("💰 Predict Diamond Price"):
    # Convert names to numbers using the same order as training
    cut_val = cut_order.index(cut)
    color_val = color_order.index(color)
    clarity_val = clarity_order.index(clarity)

    # Feature order must match training:
    # carat, cut, color, clarity, depth, table, x, y, z
    input_data = np.array(
        [[carat, cut_val, color_val, clarity_val, depth, table, x, y, z]]
    )

    prediction = model.predict(input_data)
    price = float(np.ravel(prediction)[0])

    if price < 0:
        st.warning(
            "The model returned a negative value for this combination, "
            "so the estimate is not reliable. Try different inputs."
        )
        price = 0.0

    st.balloons()

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-emoji">💎</div>
            <div class="result-label">Estimated Price</div>
            <div class="result-price">${price:,.2f}</div>
            <div class="chips">
                <span class="chip">⚖️ {carat} ct</span>
                <span class="chip">🔪 {cut}</span>
                <span class="chip">🎨 Color {color}</span>
                <span class="chip">🔍 {clarity}</span>
            </div>
            <div class="note">This is a model estimate in USD, not an official valuation.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Footer ----------
st.markdown(
    "<p style='text-align:center; color:#9a93d6; margin-top:2rem;'>"
    "Made with ❤️ using Streamlit & Machine Learning</p>",
    unsafe_allow_html=True,
)
