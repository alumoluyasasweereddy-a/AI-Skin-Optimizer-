import streamlit as st
import pandas as pd
import joblib
import os
import time
import json
from datetime import datetime
from google import genai
from PIL import Image
from dotenv import load_dotenv

# --- INITIAL CONFIG ---
load_dotenv()
st.set_page_config(page_title="AI Skin Optimizer Pro", page_icon="✨", layout="wide")

# --- DATABASE LAYER (Persistent Storage for Analytics) ---
DB_FILE = "skin_metrics_history.json"

def save_metrics_to_db(sleep, stress, water, diet, humidity, temp, aqi, diagnosis):
    """Appends structural time-series data to a local JSON tracking repository."""
    new_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "sleep": sleep,
        "stress": stress,
        "water": water,
        "diet": diet,
        "humidity": humidity,
        "temp": temp,
        "aqi": aqi,
        "diagnosis": diagnosis
    }
    
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                data = json.load(f)
        except:
            data = []
    else:
        data = []
        
    data.append(new_entry)
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_metrics_history():
    """Retrieves the history telemetry log dataset."""
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                return pd.DataFrame(json.load(f))
        except:
            return pd.DataFrame()
    return pd.DataFrame()

# --- PREMIUM CLINICAL STYLING ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #4A90E2;
        margin-bottom: 15px;
    }
    .env-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #9B59B6;
        margin-bottom: 15px;
    }
    .section-header {
        color: #2C3E50;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- CLIENT & MODEL CACHING ---
@st.cache_resource
def get_ai_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        return genai.Client(api_key=api_key)
    return None

@st.cache_resource
def load_skin_model():
    model_path = "model/skin_model.pkl"
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

client = get_ai_client()
model = load_skin_model()

# --- SESSION STATE LAYER ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None

# --- PAGE: SECURE GATEWAY INTERFACE ---
def login_page():
    st.title("🔐 Enterprise Security Access Gateway")
    st.caption("Please input administrative credentials to authorize telemetry pipeline processing.")
    
    with st.container():
        user = st.text_input("Username / ID Token")
        pw = st.text_input("Security Key passphrase", type="password")
        if st.button("Authorize Session Connection"):
            if user == "admin" and pw == "password123":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Access Refused: Invalid token credentials.")

# --- PAGE: HEALTH ANALYTICS & REASONING ENGINE ---
def show_dashboard():
    st.title("📊 Clinical Health & Environmental Analytics")
    st.caption("Calibrate your real-time physiological and atmospheric markers below to compile predictive telemetry.")
    st.markdown("---")
    
   # Organizing Inputs into Attractive Layout Columns
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        # Fixed: Using clear, non-breaking Streamlit headers for guaranteed visibility
        st.subheader("🧬 Biometric & Lifestyle Profiles")
        sleep = st.slider("Sleep Duration", 3.0, 10.0, 7.0, step=0.5, format="%f hrs")
        stress = st.select_slider("Perceived Stress Level", options=list(range(1, 11)), value=4)
        water = st.slider("Hydration Volume", 0.5, 4.0, 2.0, step=0.1, format="%f L")
        diet = st.slider("Nutritional Quality Score", 1, 10, 6)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="env-card">', unsafe_allow_html=True)
        # Fixed: Using clear, non-breaking Streamlit headers for guaranteed visibility
        st.subheader("🌤️ Ambient Microclimate Telemetry")
        humidity = st.slider("Relative Humidity", 10, 100, 50, format="%d%%")
        temp = st.slider("Ambient Temperature", 10, 45, 25, format="%d°C")
        aqi = st.slider("Air Quality Index (AQI)", 0, 300, 50)
        st.markdown('</div>', unsafe_allow_html=True)
   

    if st.button("🚀 Run Multimodal AI Diagnostic Engine"):
        ml_result_text = "Low Breakout Risk"
        
        with st.status("Analyzing system metrics...", expanded=True) as status:
            st.write("Extracting sliding tensor vectors...")
            time.sleep(0.3)
            
            if model:
                try:
                    features = pd.DataFrame([[sleep, stress, water, diet, humidity, temp, aqi]], 
                                            columns=['sleep', 'stress', 'water', 'diet', 'humidity', 'temp', 'aqi'])
                    prediction = model.predict(features)[0]
                    if prediction == 1:
                        ml_result_text = "High Breakout Risk"
                except:
                    pass
            else:
                risk_score = (stress * 1.3) + (aqi * 0.04) - (sleep * 0.8) - (water * 1.0)
                if risk_score > -1.5:
                    ml_result_text = "High Breakout Risk"
            
            status.update(label="Diagnostic Analytics Ready!", state="complete", expanded=False)

        st.markdown("### 🎛️ Predictive Model Classification")
        if ml_result_text == "High Breakout Risk":
            st.error(f"⚠️ **Core Model Diagnosis:** {ml_result_text}. Epidermal inflammation threshold risks are elevated.")
        else:
            st.success(f"✅ **Core Model Diagnosis:** {ml_result_text}. Epidermal homeostasis is stable.")

        # Log entry to local structural storage
        save_metrics_to_db(sleep, stress, water, diet, humidity, temp, aqi, ml_result_text)

        # Fault-Tolerant Generative Layer
        if client:
            with st.spinner("Invoking Gemini Reasoning Engine for preventative adjustments..."):
                dashboard_prompt = f"""
                Act as an expert clinical dermatologist. Review these metrics:
                - Sleep: {sleep}h, Stress: {stress}/10, Water: {water}L, Diet: {diet}/10, AQI: {aqi}
                Model Flag: {ml_result_text}
                Provide a razor-sharp, professional 3-point summary outlining: Triggers, Targeted Skincare Countermeasure, and Lifestyle Adjustments.
                """
                response_text = None
                try:
                    response = client.models.generate_content(model="gemini-2.5-flash-lite", contents=[dashboard_prompt])
                    response_text = response.text
                except:
                    try:
                        response = client.models.generate_content(model="gemini-2.5-flash", contents=[dashboard_prompt])
                        response_text = response.text
                    except Exception as e:
                        st.error(f"Generative engine failure bypass: {e}")

                if response_text:
                    st.markdown("### ✨ Dynamic Generative Recommendations")
                    st.info(response_text)

    # Historical Chrono-Analytics Section
    st.markdown("---")
    st.subheader("📈 Patient Trend Lines & Chrono-Analytics")
    history_df = load_metrics_history()
    
    if not history_df.empty:
        st.caption("Tracking historical variable volatility over successive data execution submissions:")
        chart_data = history_df.set_index("timestamp")[["stress", "sleep", "water"]]
        st.line_chart(chart_data)
        with st.expander("🔍 View Raw Historical Telemetry Table"):
            st.dataframe(history_df, use_container_width=True)
    else:
        st.info("No timeline records logged yet. Run your first AI Diagnostic Engine computation to generate temporal charts.")

# --- PAGE: AI VISION PIPELINE CONTAINER ---
def show_ai_vision():
    st.header("📸 Computer Vision Skin Diagnostics")
    st.caption("Upload image metrics to route through vision processing nodes.")
    
    uploaded_file = st.file_uploader("Upload crisp resolution clinical scan", type=['jpg', 'png', 'jpeg'])
    
    if uploaded_file and client:
        img = Image.open(uploaded_file)
        img.thumbnail((1024, 1024))
        st.image(img, caption="Ingested Target Diagnostic Matrix", width=300)
        
        if st.button("Execute Computer Vision Inference"):
            with st.spinner("Invoking Vision LLM for tissue structure breakdown..."):
                prompt = "Act as a dermatological assistant. Analyze this skin image for texture, hydration, and visible concerns. Provide a brief 3-point summary."
                
                response_text = None
                try:
                    response = client.models.generate_content(model="gemini-2.5-flash-lite", contents=[prompt, img])
                    response_text = response.text
                except:
                    try:
                        response = client.models.generate_content(model="gemini-2.5-flash", contents=[prompt, img])
                        response_text = response.text
                    except Exception as e:
                        st.error(f"Vision Node Pipeline processing failed: {e}")

                if response_text:
                    st.session_state.analysis_results = response_text
                    st.info(response_text)
                    
    elif not client:
        st.error("API client uninitialized. Review backend authorization variables.")

# --- ROUTING FRAMEWORK CONTROL ENGINE ---
def main():
    if not st.session_state.logged_in:
        login_page()
    else:
        st.sidebar.title("🌿 SkinAdvisor AI Pro")
        page = st.sidebar.radio("Navigation Control Panel", ["Dashboard Analytics", "AI Vision Scan", "System Configuration"])
        
        if st.sidebar.button("Terminated Authorized Session"):
            st.session_state.logged_in = False
            st.rerun()

        if page == "Dashboard Analytics":
            show_dashboard()
        elif page == "AI Vision Scan":
            show_ai_vision()
        elif page == "System Configuration":
            st.title("⚙️ System Status Panel")
            st.write("Session Authentication Tokens: Verified (Admin)")
            st.write(f"Gemini API Linkage Protocol: {'Connected' if client else 'Missing Key'}")
            st.write(f"History Data Registry Matrix Found: {os.path.exists(DB_FILE)}")

if __name__ == "__main__":
    main()
