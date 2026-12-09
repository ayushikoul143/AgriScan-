import streamlit as st
import requests
import time
from gtts import gTTS
import io
import urllib.parse
from deep_translator import GoogleTranslator

# 1. Page Setup
st.set_page_config(
    page_title="Agriscan | Organic Analysis",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- SESSION STATE MEMORY ---
if 'scan_complete' not in st.session_state:
    st.session_state.scan_complete = False
if 'scan_result' not in st.session_state:
    st.session_state.scan_result = None
if 'current_file_name' not in st.session_state:
    st.session_state.current_file_name = None
if 'weather_data' not in st.session_state:
    st.session_state.weather_data = None

# --- LIVE WEATHER SATELLITE FUNCTION ---
def get_spraying_conditions(city_name):
    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
        geo_resp = requests.get(geo_url).json()
        
        if not geo_resp.get('results'):
            return None, "Location not found. Please try a different city name."
            
        lat = geo_resp['results'][0]['latitude']
        lon = geo_resp['results'][0]['longitude']
        real_name = geo_resp['results'][0]['name']
        
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,rain,wind_speed_10m&wind_speed_unit=kmh"
        w_resp = requests.get(weather_url).json()
        
        current = w_resp['current']
        temp = current['temperature_2m']
        rain = current['rain']
        wind = current['wind_speed_10m']
        
        status = "OPTIMAL"
        color = "#39ff14" 
        reason = "Conditions are clear. It is currently safe to apply foliar sprays."
        
        if rain > 0:
            status = "DANGER"
            color = "#ff0055" 
            reason = "Rain detected. Spraying now will wash away the chemicals and waste money."
        elif wind > 15:
            status = "WARNING"
            color = "#ffcc00" 
            reason = f"High winds ({wind} km/h). Severe risk of chemical drift. Do not spray."
        elif temp > 32:
            status = "WARNING"
            color = "#ffcc00"
            reason = f"High temperature ({temp}°C). Risk of chemical burn and rapid evaporation."
            
        return {
            "name": real_name, "temp": temp, "wind": wind, "rain": rain, 
            "status": status, "color": color, "reason": reason
        }, None
        
    except Exception as e:
        return None, f"Satellite link failed: {str(e)}"

# Function to convert text to speech
def create_audio_bytes(text_to_read, lang_code='en'):
    tts = gTTS(text=text_to_read, lang=lang_code, slow=False)
    fp = io.BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    return fp

def generate_prescription_text(result):
    text = f"--- AGRISCAN FIELD PRESCRIPTION ---\n\n"
    text += f"DIAGNOSIS: {result.get('disease_name', 'Unknown')}\n"
    text += f"SEVERITY: {result.get('severity', 'Unknown').upper()}\n\n"
    text += "TREATMENT PROTOCOL:\n"
    for t in result.get('treatment', []):
        text += f"- {t}\n"
    text += "\n-----------------------------------\nSave this file and show it to your local agricultural supply store."
    return text

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='font-family: \"Cinzel\", serif; color: #fde047; text-align: center;'>🌿 AGRISCAN</h2>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: #b45309; margin-top: 0;'>", unsafe_allow_html=True)
    
    # The Navigation Menu
    st.markdown("<h3 style='color: #6ee7b7; font-family: \"Cinzel\", serif; font-size: 1.1rem;'>SYSTEM MODULES</h3>", unsafe_allow_html=True)
    page_selection = st.radio("", [
        "👁️ Pathology Scanner", 
        "🌦️ Weather Advisor", 
        "🧮 Chem-Mix Calculator", 
        "🛒 Market Finder"
    ])
    
    st.markdown("<hr style='border-color: #b45309;'>", unsafe_allow_html=True)
    if st.session_state.scan_result and st.session_state.scan_result.get("disease_detected"):
        st.markdown(f"<div style='background: rgba(153, 27, 27, 0.3); padding: 10px; border-radius: 10px; border: 1px solid #991b1b;'><p style='color:#fca5a5; margin:0; font-size:0.9rem;'><strong>Current Target:</strong><br>{st.session_state.scan_result.get('disease_name')}</p></div>", unsafe_allow_html=True)
    else:
        st.markdown("<div style='background: rgba(5, 150, 105, 0.2); padding: 10px; border-radius: 10px; border: 1px solid #059669;'><p style='color:#6ee7b7; margin:0; font-size:0.9rem;'><strong>Status:</strong> Awaiting Subject</p></div>", unsafe_allow_html=True)

api_url = "http://leaf-diseases-detect.vercel.app" 

# ==========================================
# DYNAMIC THEME SYSTEM
# ==========================================
themes = {
    "👁️ Pathology Scanner": {
        "primary": "#059669",
        "secondary": "#d97706",
        "accent": "#6ee7b7",
        "text": "#a7f3d0",
        "background_gradient": "linear-gradient(110deg, rgba(1, 10, 5, 0.9) 0%, rgba(6, 78, 59, 0.8) 50%, rgba(1, 10, 5, 0.9) 100%)",
        "background_image": "url('https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?q=80&w=2000&auto=format&fit=crop')",
        "button_gradient": "linear-gradient(135deg, rgba(6, 78, 59, 0.9) 0%, rgba(217, 119, 6, 0.85) 100%)"
    },
    "🌦️ Weather Advisor": {
        "primary": "#2563eb",
        "secondary": "#60a5fa",
        "accent": "#93c5fd",
        "text": "#bfdbfe",
        "background_gradient": "linear-gradient(110deg, rgba(2, 6, 23, 0.9) 0%, rgba(30, 58, 138, 0.8) 50%, rgba(2, 6, 23, 0.9) 100%)",
        "background_image": "url('https://images.unsplash.com/photo-1507400492013-162706c8c05e?q=80&w=2000&auto=format&fit=crop')",
        "button_gradient": "linear-gradient(135deg, rgba(30, 58, 138, 0.9) 0%, rgba(59, 130, 246, 0.85) 100%)"
    },
    "🧮 Chem-Mix Calculator": {
        "primary": "#7c3aed",
        "secondary": "#a78bfa",
        "accent": "#c4b5fd",
        "text": "#ddd6fe",
        "background_gradient": "linear-gradient(110deg, rgba(10, 4, 30, 0.9) 0%, rgba(88, 28, 135, 0.8) 50%, rgba(10, 4, 30, 0.9) 100%)",
        "background_image": "url('https://images.unsplash.com/photo-1532187863486-abf9dbad1b69?q=80&w=2000&auto=format&fit=crop')",
        "button_gradient": "linear-gradient(135deg, rgba(88, 28, 135, 0.9) 0%, rgba(124, 58, 237, 0.85) 100%)"
    },
    "🛒 Market Finder": {
        "primary": "#d97706",
        "secondary": "#f59e0b",
        "accent": "#fcd34d",
        "text": "#fed7aa",
        "background_gradient": "linear-gradient(110deg, rgba(20, 10, 2, 0.9) 0%, rgba(146, 64, 14, 0.8) 50%, rgba(20, 10, 2, 0.9) 100%)",
        "background_image": "url('https://images.unsplash.com/photo-1488459716781-31db52582fe9?q=80&w=2000&auto=format&fit=crop')",
        "button_gradient": "linear-gradient(135deg, rgba(146, 64, 14, 0.9) 0%, rgba(217, 119, 6, 0.85) 100%)"
    }
}

current_theme = themes[page_selection]

# Dynamic CSS
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;800&family=Montserrat:wght@400;500;600&display=swap');

[data-testid="stHeader"], .stAppHeader {{ background: transparent !important; }}

html, body, [class*="css"], .stApp {{
    font-family: 'Montserrat', sans-serif !important;
    color: {current_theme['text']} !important; 
    background-image: 
        radial-gradient(ellipse 25% 100% at 50% 50%, rgba(217, 119, 6, 0.25) 0%, transparent 100%),
        {current_theme['background_gradient']},
        {current_theme['background_image']};
    background-size: 100% 100%, 300% 300%, cover !important;
    background-position: center, 0% 50%, center !important;
    background-attachment: fixed !important;
    background-blend-mode: screen, normal, normal !important;
    animation: cateyeShift 12s ease-in-out infinite alternate !important;
    transition: all 0.5s ease !important;
}}

@keyframes cateyeShift {{
    0% {{ background-position: 50% 50%, 0% 50%, center; }}
    100% {{ background-position: 50% 50%, 100% 50%, center; }}
}}

[data-testid="stSidebar"] {{
    background-image: 
        linear-gradient(rgba(2, 20, 10, 0.92), rgba(2, 20, 10, 0.98)),
        url('https://images.unsplash.com/photo-1462524500090-89443873e2b4?q=80&w=800&auto=format&fit=crop') !important;
    background-size: cover !important;
    background-position: center !important;
    border-right: 1px solid {current_theme['primary']} !important; 
}}
[data-testid="stSidebar"] * {{ color: {current_theme['accent']} !important; }}

audio {{ filter: invert(90%) hue-rotate(180deg) brightness(1.2) contrast(1.2); width: 100%; border-radius: 30px; }}
div[role="radiogroup"] > label {{ color: #fde047 !important; font-weight: 600 !important; }}

.page-title {{
    font-family: 'Cinzel', serif;
    font-size: 3.5rem;
    font-weight: 800;
    letter-spacing: 3px;
    background: linear-gradient(to right, {current_theme['primary']}, {current_theme['accent']}, {current_theme['primary']});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
    text-shadow: 0px 5px 15px rgba(217, 119, 6, 0.2);
    text-align: center;
}}
.page-subtitle {{ font-size: 1.2rem; color: {current_theme['text']}; font-weight: 500; text-align: center; margin-bottom: 30px; }}

div.stButton > button {{
    background-image: {current_theme['button_gradient']}, url('https://images.unsplash.com/photo-1550989460-0adf9ea622e2?q=80&w=600&auto=format&fit=crop') !important;
    background-size: cover !important; background-blend-mode: overlay !important;
    color: #fef3c7 !important; border: 1px solid {current_theme['accent']} !important; border-radius: 30px !important;
    padding: 1rem 2rem !important; font-family: 'Cinzel', serif !important; font-size: 1.2rem !important;
    font-weight: 800 !important; box-shadow: 0 8px 25px rgba(217, 119, 6, 0.3) !important;
    transition: all 0.4s ease !important; width: 100% !important;
}}
div.stButton > button:hover {{ transform: translateY(-4px) !important; box-shadow: 0 15px 40px rgba(217, 119, 6, 0.5) !important; border-color: #fef3c7 !important; }}

[data-testid="stFileUploadDropzone"] {{
    background-image: linear-gradient(rgba(2, 44, 34, 0.8), rgba(2, 44, 34, 0.8)), url('https://images.unsplash.com/photo-1615800098779-1be32e60cca3?q=80&w=600&auto=format&fit=crop') !important;
    background-size: cover !important; background-blend-mode: multiply !important; border: 2px dashed {current_theme['primary']} !important; border-radius: 20px !important; padding: 3rem !important;
}}
[data-testid="stFileUploadDropzone"] * {{ color: {current_theme['accent']} !important; }}
[data-testid="stFileUploadDropzone"] button {{ background: rgba(6, 78, 59, 0.9) !important; color: {current_theme['accent']} !important; border-radius: 15px !important; border: 1px solid {current_theme['primary']} !important; }}

.result-card {{
    background-image: linear-gradient(rgba(2, 30, 20, 0.9), rgba(2, 30, 20, 0.95)), url('https://images.unsplash.com/photo-1501004318641-b39e6451bec6?q=80&w=800&auto=format&fit=crop') !important;
    background-size: cover !important; backdrop-filter: blur(10px); border-radius: 25px; padding: 2.5rem; border: 1px solid {current_theme['primary']}; box-shadow: 0 15px 40px rgba(0,0,0,0.7);
}}

.diagnosis-header {{ font-family: 'Cinzel', serif; color: {current_theme['accent']}; font-size: 2.2rem; font-weight: 700; margin-top: 0; margin-bottom: 1rem; border-bottom: 1px solid rgba(217, 119, 6, 0.3); padding-bottom: 10px; }}
.tag {{ display: inline-block; padding: 8px 18px; border-radius: 30px; font-weight: 600; font-size: 0.9rem; margin-right: 10px; margin-bottom: 15px; border: 1px solid; }}
.tag-type {{ background: rgba(5, 150, 105, 0.3); color: #6ee7b7; border-color: #059669; }}
.tag-mild {{ background: rgba(217, 119, 6, 0.3); color: #fde047; border-color: #d97706; }}
.tag-severe {{ background: rgba(153, 27, 27, 0.3); color: #fca5a5; border-color: #991b1b; }}
.tag-success {{ background: rgba(6, 78, 59, 0.5); color: #a7f3d0; border-color: #059669; }}

.friendly-list {{ list-style: none; padding-left: 0; }}
.friendly-list li {{ position: relative; padding-left: 30px; margin-bottom: 12px; color: {current_theme['text']}; }}
.friendly-list li::before {{ content: "🪷"; position: absolute; left: 0; }}
.section-title {{ font-family: 'Cinzel', serif; color: {current_theme['secondary']}; font-weight: 700; font-size: 1.3rem; margin-top: 1.5rem; margin-bottom: 10px; }}

[data-testid="stNumberInput"] input, [data-testid="stTextInput"] input {{ background-color: rgba(2, 44, 34, 0.8) !important; color: {current_theme['accent']} !important; border: 1px solid {current_theme['primary']} !important; border-radius: 10px !important; }}

div.stDownloadButton > button, a.market-link {{
    background: rgba(217, 119, 6, 0.2) !important; border: 1px solid {current_theme['primary']} !important; color: {current_theme['accent']} !important; border-radius: 10px !important; font-size: 1rem !important; padding: 0.8rem 1rem !important; text-decoration: none !important; display: block; text-align: center; font-family: 'Montserrat', sans-serif !important; box-shadow: none !important; margin-top: 10px;
}}
div.stDownloadButton > button:hover, a.market-link:hover {{ background: rgba(217, 119, 6, 0.5) !important; color: #fff !important; }}

/* Custom Sidebar Navigation Styling */
div.row-widget.stRadio > div {{ background: rgba(2, 20, 10, 0.5); padding: 10px; border-radius: 15px; border: 1px solid {current_theme['primary']}; }}
</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE 1: PATHOLOGY SCANNER
# ==========================================
if page_selection == "👁️ Pathology Scanner":
    st.markdown("<h1 class='page-title'>CORE SCANNER</h1>", unsafe_allow_html=True)
    st.markdown("<p class='page-subtitle'>Upload cellular imagery for deep-root pathogen analysis.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1.3], gap="large")

    with col1:
        st.markdown("<h3 class='section-title'>I. VISUAL INTAKE</h3>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png", "webp"])
        
        if uploaded_file is not None:
            if st.session_state.current_file_name != uploaded_file.name:
                st.session_state.scan_complete = False
                st.session_state.scan_result = None
                st.session_state.current_file_name = uploaded_file.name
                
            st.markdown("<div style='border: 1px solid #d97706; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 20px rgba(0,0,0,0.5); margin-top: 10px; margin-bottom: 20px;'>", unsafe_allow_html=True)
            st.image(uploaded_file, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
            if st.button("🌸 PROCESS IMAGERY 🌿"):
                st.session_state.scan_complete = True
        else:
            st.session_state.scan_complete = False
            st.session_state.scan_result = None
            st.session_state.current_file_name = None

    with col2:
        st.markdown("<h3 class='section-title'>II. ORGANIC OUTPUT</h3>", unsafe_allow_html=True)
        
        if uploaded_file is None:
            st.markdown("""<div class='result-card' style='text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 350px;'>
            <span style='font-size: 4rem; color: #d97706;'>🪷</span>
            <h3 style='font-family: "Cinzel", serif; color: #6ee7b7; margin-top: 15px;'>DORMANT</h3>
            <p style='color: #059669;'>Provide a specimen on the left to awaken the analysis engine.</p>
            </div>""", unsafe_allow_html=True)

        elif uploaded_file is not None and st.session_state.scan_complete:
            if st.session_state.scan_result is None:
                with st.spinner("EXAMINING CELLULAR TISSUE..."):
                    try:
                        time.sleep(1.2) 
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                        response = requests.post(f"{api_url}/disease-detection-file", files=files)
                        if response.status_code == 200:
                            st.session_state.scan_result = response.json()
                        else:
                            st.error("UPLINK FAILED.")
                    except Exception as e:
                        st.error(f"ANALYSIS INTERRUPTED: {str(e)}")
            
            if st.session_state.scan_result is not None:
                result = st.session_state.scan_result
                
                if result.get("disease_type") == "invalid_image":
                    st.markdown(f"<div class='result-card' style='border-color: #991b1b;'><h2 class='diagnosis-header' style='color: #fca5a5;'>SPECIMEN REJECTED 🥀</h2><p style='color: #f87171;'>The eye cannot perceive botanical material in this image.</p></div>", unsafe_allow_html=True)

                elif result.get("disease_detected"):
                    sev = str(result.get('severity', '')).lower()
                    sev_class = 'tag-severe' if sev == 'severe' else 'tag-mild'
                    
                    st.markdown(f"""<div class='result-card'>
                    <h2 class='diagnosis-header'>{result.get('disease_name', 'UNKNOWN ANOMALY')} 🍂</h2>
                    <div><span class='tag tag-type'>CLASS: {str(result.get('disease_type', 'N/A')).upper()}</span><span class='tag {sev_class}'>SEVERITY: {str(result.get('severity', 'N/A')).upper()}</span></div>
                    <div class='section-title'>RESTORATION PATH:</div>
                    <ul class='friendly-list'>{''.join([f"<li>{t}</li>" for t in result.get('treatment', [])])}</ul>
                    </div>""", unsafe_allow_html=True)

                    # Export Option
                    prescription_txt = generate_prescription_text(result)
                    st.download_button("💾 Download Offline Prescription File", data=prescription_txt, file_name="Agriscan_Prescription.txt", mime="text/plain")

                    # Audio Dictation
                    st.markdown("<h3 class='section-title'>🔊 Audio Dictation</h3>", unsafe_allow_html=True)
                    audio_lang = st.radio("Language / भाषा:", ["English", "Hindi (हिन्दी)"], horizontal=True)
                    treatments_text = "Here is your treatment plan. " + ". ".join(result.get('treatment', []))
                    
                    if audio_lang == "Hindi (हिन्दी)":
                        translated_text = GoogleTranslator(source='en', target='hi').translate(treatments_text)
                        audio_data = create_audio_bytes(translated_text, lang_code='hi')
                    else:
                        audio_data = create_audio_bytes(treatments_text, lang_code='en')
                    st.audio(audio_data, format='audio/mp3')
                else:
                    st.markdown("<div class='result-card' style='border-color: #059669;'><h2 class='diagnosis-header' style='color: #6ee7b7;'>SPECIMEN THRIVING 🌸</h2><p style='font-size: 1.2rem; color: #a7f3d0;'>The tissue is vibrant. No anomalies were found.</p></div>", unsafe_allow_html=True)

# ==========================================
# PAGE 2: WEATHER ADVISOR
# ==========================================
elif page_selection == "🌦️ Weather Advisor":
    st.markdown("<h1 class='page-title'>SATELLITE WEATHER</h1>", unsafe_allow_html=True)
    st.markdown("<p class='page-subtitle'>Check live meteorological data to ensure optimal spraying conditions.</p>", unsafe_allow_html=True)
    

    city_input = st.text_input("Enter Farm Location (City/Town)", placeholder="e.g., Jammu, Pune...")
    if st.button("📡 PING SATELLITE"):
        if city_input:
            with st.spinner("Linking to Open-Meteo Satellite..."):
                data, err = get_spraying_conditions(city_input)
                if err:
                    st.error(err)
                else:
                    st.session_state.weather_data = data
        else:
            st.warning("Please enter a location.")
            
    if st.session_state.weather_data:
        wd = st.session_state.weather_data
        st.markdown(f"""
        <div style='background: rgba(2, 20, 10, 0.8); border-left: 5px solid {wd["color"]}; padding: 25px; border-radius: 15px; margin-top: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.5);'>
            <h2 style='color: {wd["color"]}; font-family: "Cinzel", serif; margin-top: 0;'>{wd["status"]}</h2>
            <h4 style='color: #fde047; margin-bottom: 20px;'>Location: {wd["name"]}</h4>
            <div style='display: flex; justify-content: space-between; margin-bottom: 20px;'>
                <span style='color: #a7f3d0; font-size: 1.4rem;'>🌡️ <strong>{wd["temp"]}°C</strong></span>
                <span style='color: #a7f3d0; font-size: 1.4rem;'>💨 <strong>{wd["wind"]} km/h</strong></span>
                <span style='color: #a7f3d0; font-size: 1.4rem;'>🌧️ <strong>{wd["rain"]} mm</strong></span>
            </div>
            <p style='color: #6ee7b7; font-size: 1.1rem; border-top: 1px solid rgba(110, 231, 183, 0.3); padding-top: 15px;'>{wd["reason"]}</p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# PAGE 3: CHEM-MIX CALCULATOR
# ==========================================
elif page_selection == "🧮 Chem-Mix Calculator":
    st.markdown("<h1 class='page-title'>FIELD CALCULATOR</h1>", unsafe_allow_html=True)
    st.markdown("<p class='page-subtitle'>Compute exact chemical or organic spray volume based on your field size.</p>", unsafe_allow_html=True)
    
 
    calc_col1, calc_col2 = st.columns(2)
    with calc_col1:
        area = st.number_input("Total Field Size", min_value=0.1, value=1.0, step=0.1)
    with calc_col2:
        unit = st.selectbox("Measurement Unit", ["Acres", "Hectares"])
        
    multiplier = 200 if unit == "Acres" else 500
    water_needed = area * multiplier
    chemical_needed = (water_needed * 2.5) / 1000 
    
    st.markdown(f"""
    <div style='background: rgba(2, 20, 10, 0.8); padding: 25px; border-radius: 15px; border-left: 4px solid {current_theme["primary"]}; margin-top: 20px;'>
        <h3 style='color: #fde047; margin-top: 0; font-family: "Cinzel", serif;'>Required Volume for {area} {unit}:</h3>
        <ul style='color: #6ee7b7; font-size: 1.3rem; margin-bottom: 20px; line-height: 1.8;'>
            <li>💧 Pure Water Required: <strong>{water_needed:.1f} Liters</strong></li>
            <li>🧪 Active Chemical/Fungicide: <strong>{chemical_needed:.2f} Liters</strong> (or kg)</li>
        </ul>
        <p style='color: #9ca3af; font-size: 0.9rem; border-top: 1px dashed #4b5563; padding-top: 15px;'>* Baseline calculation assumes standard 2.5ml per Liter dilution. Always verify with specific product label instructions.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# PAGE 4: MARKET FINDER
# ==========================================
elif page_selection == "🛒 Market Finder":
    st.markdown("<h1 class='page-title'>MARKET UPLINK</h1>", unsafe_allow_html=True)
    st.markdown("<p class='page-subtitle'>Locate treatments and agricultural supplies in your region.</p>", unsafe_allow_html=True)
    
    
    
    # If a disease was scanned, pre-fill it!
    default_search = ""
    if st.session_state.scan_result and st.session_state.scan_result.get("disease_detected"):
        default_search = f"fungicide for {st.session_state.scan_result.get('disease_name')}"
        st.info(f"Auto-filled based on your recent scan: **{st.session_state.scan_result.get('disease_name')}**")
        
    search_query = st.text_input("What treatment are you looking for?", value=default_search, placeholder="e.g., Copper Fungicide, Neem Oil...")
    
    if search_query:
        query = urllib.parse.quote(f"Buy {search_query} near me agricultural store")
        search_url = f"https://www.google.com/search?q={query}"
        
        st.markdown(f"""
        <div style='text-align: center; margin-top: 30px;'>
            <h3 style='color: #fde047; font-family: "Cinzel", serif;'>Ready to Search</h3>
            <p style='color: #a7f3d0;'>Click below to open a secure search for local suppliers.</p>
            <a href='{search_url}' target='_blank' class='market-link' style='padding: 1rem 3rem !important; font-size: 1.3rem !important; display: inline-block;'>
                🔍 Search Local Stores
            </a>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)