import os
import sys
from pathlib import Path
from PIL import Image
import streamlit as st

# Add current directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import config
from predict import load_model, predict_image
from weather import get_weather_data
from advisory import get_advisory

# ----------------------------------------------------
# Streamlit Page Config & Theme
# ----------------------------------------------------
st.set_page_config(
    page_title="CropGuard AI — Crop Doctor & Climate Advisory",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-title {
        color: #1b5e20;
        font-family: 'Segoe UI', Roboto, sans-serif;
        font-weight: 700;
        font-size: 2.4rem;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        color: #388e3c;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 1.5rem;
    }
    .card-box {
        background-color: #f1f8e9;
        border-radius: 12px;
        padding: 20px;
        border-left: 6px solid #4caf50;
        margin-bottom: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .alert-box {
        background-color: #fff3e0;
        border-radius: 12px;
        padding: 15px;
        border-left: 6px solid #ff9800;
        margin-bottom: 15px;
    }
    .danger-box {
        background-color: #ffebee;
        border-radius: 12px;
        padding: 15px;
        border-left: 6px solid #f44336;
        margin-bottom: 15px;
    }
    .success-box {
        background-color: #e8f5e9;
        border-radius: 12px;
        padding: 15px;
        border-left: 6px solid #2e7d32;
        margin-bottom: 15px;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: bold;
        color: #2e7d32;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #555;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# Sidebar Controls
# ----------------------------------------------------
st.sidebar.image(str(config.LOGO_PATH) if config.LOGO_PATH.exists() else "🌱", width=250)
st.sidebar.markdown("## 📍 Farmer Information")

user_location = st.sidebar.text_input("Enter City / Location", value="Sacramento", help="Enter city name for live weather advisory")

crop_filter = st.sidebar.selectbox(
    "Optional Crop Filter",
    options=["All Crops", "Apple", "Blueberry", "Cherry", "Corn", "Grape", "Orange", "Peach", "Pepper", "Potato", "Raspberry", "Soybean", "Squash", "Strawberry", "Tomato"]
)

demo_mode = st.sidebar.checkbox("Enable Demo Weather Mode", value=False, help="Use pre-set weather values for offline demo")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🤖 Model Status")

model_available = config.MODEL_PATH.exists() and config.CLASS_MAPPING_PATH.exists()
if model_available:
    st.sidebar.success("✅ PyTorch Model Loaded & Ready")
else:
    st.sidebar.error("⚠️ Model not found!")
    st.sidebar.info("Please run `python train.py --epochs 3` in your terminal to train and save the model.")

st.sidebar.markdown("---")
st.sidebar.caption("CropGuard AI v1.0 — Powered by PyTorch & Open-Meteo API")


# ----------------------------------------------------
# Main Interface Header
# ----------------------------------------------------
st.markdown("<div class='main-title'>🌱 CropGuard AI</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>AI-powered crop disease detection + climate-aware agricultural advisory</div>", unsafe_allow_html=True)

# Display notice if model missing
if not model_available:
    st.warning("⚠️ **Model Not Found**: The AI classifier checkpoint is missing. Please run `python train.py --epochs 3` to initialize the model before running predictions.")

# Layout Columns
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown("### 📸 Step 1 — Upload Leaf Photo")
    uploaded_file = st.file_uploader(
        "Choose a high-resolution photo of an affected leaf",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear image showing leaf symptoms"
    )

    image = None
    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file).convert("RGB")
            st.image(image, caption="Uploaded Leaf Image", use_container_width=True)
        except Exception as e:
            st.error("Unable to process this image file. Please upload a clear JPG/PNG photo.")

    else:
        st.info("👆 Please upload a crop leaf image to start the diagnosis.")
        # Provide sample image option or instructions
        st.markdown("""
        **Tips for best diagnosis:**
        - Ensure good lighting and crisp focus on leaf symptoms.
        - Avoid extreme glare or heavily shadowed areas.
        - Include both upper and lower leaf damage if visible.
        """)

# Prediction & Advisory Pipeline
if image is not None:
    with col_right:
        st.markdown("### 🤖 Step 2 — AI Diagnosis")
        
        if not model_available:
            st.error("Cannot perform diagnosis because `models/crop_disease_model.pth` is missing.")
        else:
            with st.spinner("Analyzing leaf pathology with PyTorch MobileNetV3..."):
                try:
                    pred_res = predict_image(image)
                except Exception as e:
                    st.error(f"Error during image prediction: {e}")
                    pred_res = None

            if pred_res:
                # Top metrics display
                m1, m2, m3 = st.columns(3)
                with m1:
                    st.markdown(f"<div class='metric-label'>Crop Type</div><div class='metric-value'>{pred_res['crop']}</div>", unsafe_allow_html=True)
                with m2:
                    disease_color = "#388e3c" if pred_res['is_healthy'] else "#d32f2f"
                    st.markdown(f"<div class='metric-label'>Condition</div><div class='metric-value' style='color:{disease_color};'>{pred_res['disease']}</div>", unsafe_allow_html=True)
                with m3:
                    st.markdown(f"<div class='metric-label'>AI Confidence</div><div class='metric-value'>{pred_res['confidence']}%</div>", unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.progress(min(int(pred_res['confidence']), 100))

                # Low-confidence warning rule
                if pred_res['is_low_confidence']:
                    st.warning("⚠️ **Low-confidence prediction**: Confidence is under 60%. Please upload a clearer, well-lit photo showing the affected leaf area.")

                # Top 3 predictions expander
                with st.expander("🔍 View Top 3 AI Predictions"):
                    for idx, p in enumerate(pred_res['top_predictions'], 1):
                        st.write(f"**{idx}. {p['formatted']}** — {p['confidence']}% confidence")

                st.caption("ℹ️ *This AI result is an advisory aid, not a guaranteed diagnosis. For severe or rapidly spreading disease, consult a local agricultural expert.*")

    # Bottom Sections: Weather & Actionable Advisory
    if model_available and pred_res:
        st.markdown("---")
        st.markdown("### 🌦 Step 3 — Live Climate Conditions")

        with st.spinner(f"Retrieving current weather for '{user_location}'..."):
            weather_res = get_weather_data(user_location, use_demo=demo_mode)

        if weather_res.get("is_demo_data"):
            st.info(f"ℹ️ **Demo Weather Mode**: {weather_res.get('error_message', 'Using demo weather metrics.')}")

        w1, w2, w3, w4 = st.columns(4)
        with w1:
            st.metric("🌡 Temperature", f"{weather_res['temperature']} °C")
        with w2:
            st.metric("💧 Relative Humidity", f"{weather_res['humidity']} %")
        with w3:
            st.metric("🌧 Rain Probability", f"{weather_res['rain_probability']} %")
        with w4:
            st.metric("💨 Wind Speed", f"{weather_res['wind_speed']} km/h")

        st.caption(f"📍 Location: **{weather_res['location']}** | Condition: **{weather_res['weather_condition']}** | {weather_res['forecast_summary']}")

        # Step 4 — Climate-Aware Advisory Engine
        st.markdown("---")
        st.markdown("### 🚜 Step 4 — Climate-Aware Action Plan")

        advisory_res = get_advisory(pred_res, weather_res)

        # 1. Status & Severity Card
        severity_class = "danger-box" if advisory_res['severity'] in ['Critical', 'High'] else ("alert-box" if advisory_res['severity'] in ['Moderate', 'Moderate to High'] else "success-box")
        
        st.markdown(f"""
        <div class='{severity_class}'>
            <h4>🚨 Disease Status & Severity: {advisory_res['severity']}</h4>
            <p>{advisory_res['summary']}</p>
        </div>
        """, unsafe_allow_html=True)

        adv_col1, adv_col2 = st.columns(2)

        with adv_col1:
            st.markdown("#### 🌿 What to do now (Immediate Action)")
            for act in advisory_res['actions']:
                st.write(f"- {act}")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("#### 🛡 Long-Term Prevention & Management")
            for prev in advisory_res['prevention']:
                st.write(f"- {prev}")

        with adv_col2:
            st.markdown("#### 🌧 Weather Risk Assessment")
            if advisory_res['weather_risk_points']:
                for wr in advisory_res['weather_risk_points']:
                    st.write(f"- {wr}")
            else:
                st.write("✅ No adverse weather risks currently threatening treatment application.")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("#### 🕒 Recommended Action & Spraying Window")
            
            window_box = "success-box" if advisory_res['can_spray'] else "alert-box"
            st.markdown(f"""
            <div class='{window_box}'>
                <strong>{advisory_res['safe_window']}</strong>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.caption(advisory_res['disclaimer'])
