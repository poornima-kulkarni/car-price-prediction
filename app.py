import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #f8f9fb; }
    .stButton>button {
        background-color: #1a73e8;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        border: none;
        width: 100%;
    }
    .stButton>button:hover { background-color: #1558b0; }
    .result-box {
        background: linear-gradient(135deg, #1a73e8, #0d47a1);
        color: white;
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        margin-top: 1.5rem;
    }
    .result-box h2 { margin: 0; font-size: 2.5rem; }
    .result-box p  { margin: 0.3rem 0 0; opacity: 0.85; }
    .section-header {
        font-size: 1rem;
        font-weight: 600;
        color: #444;
        margin-bottom: 0.25rem;
        margin-top: 1.25rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.title("🚗 Car Price Predictor")
st.markdown("Fill in the details below to get an estimated market price for your car.")
st.divider()

# ── Load model ────────────────────────────────────────────────────────────────
MODEL_PATH = "car_price_model.pkl"

@st.cache_resource
def load_model():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            return pickle.load(f)
    return None

model = load_model()

if model is None:
    st.info(
        "⚠️ **Model file not found.**  \n"
        "Export your trained model from the notebook with:  \n"
        "```python\nimport pickle\nwith open('car_price_model.pkl', 'wb') as f:\n    pickle.dump(best_model, f)\n```\n"
        "Then place `car_price_model.pkl` in the same directory as this app.  \n\n"
        "You can still explore the UI below.",
        icon="ℹ️",
    )

# ── Input form ────────────────────────────────────────────────────────────────
manufacturers = [
    "HYUNDAI", "TOYOTA", "MERCEDES-BENZ", "FORD", "CHEVROLET", "HONDA",
    "BMW", "LEXUS", "KIA", "NISSAN", "VOLKSWAGEN", "AUDI", "OPEL",
    "JEEP", "MITSUBISHI", "MAZDA", "SUBARU", "BUICK", "ACURA", "PORSCHE",
    "VOLVO", "LAND ROVER", "DODGE", "CHRYSLER", "PONTIAC", "SATURN",
    "INFINITI", "CADILLAC", "LINCOLN", "GMC", "SSANGYONG", "DAEWOO",
    "SKODA", "SEAT", "FIAT", "ALFA ROMEO", "RENAULT", "PEUGEOT", "CITROEN",
    "MINI", "JAGUAR", "TESLA", "LAMBORGHINI", "FERRARI", "MASERATI",
    "ASTON MARTIN", "BENTLEY", "ROLLS-ROYCE", "GREATWALL", "OTHER"
]

categories   = ["Sedan", "Jeep", "Hatchback", "Minivan", "Coupe", "Universal", "Microbus", "Goods wagon", "Cabriolet", "Limousine", "Pickup"]
gear_types   = ["Automatic", "Tiptronic", "Variator", "Manual"]
drive_wheels = ["4x4", "Front", "Rear"]

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-header">🏭 Make & Type</div>', unsafe_allow_html=True)
        manufacturer = st.selectbox("Manufacturer", sorted(manufacturers))
        category     = st.selectbox("Category", categories)

        st.markdown('<div class="section-header">📅 Age & Mileage</div>', unsafe_allow_html=True)
        prod_year = st.number_input("Production Year", min_value=1970, max_value=2025, value=2015, step=1)
        mileage   = st.number_input("Mileage (km)", min_value=0, max_value=1_000_000, value=100_000, step=1000)

        st.markdown('<div class="section-header">⚙️ Engine</div>', unsafe_allow_html=True)
        engine_volume = st.number_input("Engine Volume (L)", min_value=0.5, max_value=10.0, value=2.0, step=0.1)
        cylinders     = st.selectbox("Cylinders", [2, 3, 4, 5, 6, 8, 10, 12, 16], index=2)

    with col2:
        st.markdown('<div class="section-header">🔧 Transmission & Drive</div>', unsafe_allow_html=True)
        gear_box    = st.selectbox("Gear Box Type", gear_types)
        drive       = st.selectbox("Drive Wheels", drive_wheels)

        st.markdown('<div class="section-header">🚪 Doors & Safety</div>', unsafe_allow_html=True)
        doors   = st.selectbox("Number of Doors", [2, 3, 4, 5], index=2)
        airbags = st.slider("Airbags", min_value=0, max_value=16, value=4)

        st.markdown('<div class="section-header">🪑 Interior</div>', unsafe_allow_html=True)
        leather = st.radio("Leather Interior", ["Yes", "No"], horizontal=True)

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("🔍 Predict Price")

# ── Prediction ────────────────────────────────────────────────────────────────
if submitted:
    car_age       = 2025 - prod_year
    leather_val   = 1 if leather == "Yes" else 0

    input_data = pd.DataFrame([{
        "Leather interior": leather_val,
        "Engine volume":    engine_volume,
        "Mileage":          float(mileage),
        "Cylinders":        float(cylinders),
        "Doors":            float(doors),
        "Airbags":          airbags,
        "Car_age":          car_age,
        "Manufacturer":     manufacturer,
        "Category":         category,
        "Gear box type":    gear_box,
        "Drive wheels":     drive,
    }])

    if model is not None:
        try:
            predicted_price = model.predict(input_data)[0]
            predicted_price = max(0, predicted_price)

            st.markdown(f"""
            <div class="result-box">
                <p>Estimated Market Price</p>
                <h2>${predicted_price:,.0f}</h2>
                <p style="font-size:0.85rem; margin-top:0.75rem;">
                    {manufacturer} · {category} · {prod_year} · {mileage:,} km
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Feature summary
            with st.expander("📋 Input Summary"):
                summary = input_data.copy()
                summary["Leather interior"] = "Yes" if leather_val else "No"
                summary["Car_age"] = f"{car_age} years"
                st.dataframe(summary.T.rename(columns={0: "Value"}), use_container_width=True)

        except Exception as e:
            st.error(f"Prediction failed: {e}")
    else:
        # Demo mode – show a mock result
        st.markdown("""
        <div class="result-box">
            <p>Demo Mode — Load model for real predictions</p>
            <h2>$???,???</h2>
            <p style="font-size:0.85rem; margin-top:0.75rem;">Place car_price_model.pkl next to app.py</p>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption("Model: XGBoost Regressor · R² ≈ 0.76 · MAE ≈ $3,576 · Built with Streamlit")