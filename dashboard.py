import streamlit as st
from main import run_livestock_advisor

# Set page config
st.set_page_config(page_title="Livestock Health Advisor", page_icon="🐄", layout="wide")

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 30px;
    }
p    .input-section {
        background-color: #f0f8ff;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .output-section {
        background-color: #e8f5e8;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
    }
    .footer {
        text-align: center;
        margin-top: 50px;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🐄 Livestock Health & Optimization Advisor</h1>', unsafe_allow_html=True)
st.markdown("### AI-Powered Analysis for Livestock Health, Nutrition, and Environment")

# Input Section
st.markdown('<div class="input-section">', unsafe_allow_html=True)
st.subheader("📝 Input Parameters")

col1, col2 = st.columns(2)

with col1:
    symptoms = st.text_input("Enter Symptoms (e.g., fever, cough)", placeholder="Describe the symptoms here...")
    animal_type = st.selectbox("Select Animal Type", ["Cow", "Goat", "Buffalo", "Sheep", "Poultry"])

with col2:
    temperature = st.number_input("Barn Temperature (°C)", min_value=0, max_value=50, value=25, step=1)
    humidity = st.number_input("Barn Humidity (%)", min_value=0, max_value=100, value=60, step=1)

st.markdown('</div>', unsafe_allow_html=True)

# Analyze Button
if st.button("🔍 Analyze Livestock Health", type="primary", use_container_width=True):
    with st.spinner("🤖 AI is analyzing your livestock data..."):
        result = run_livestock_advisor(symptoms, animal_type, temperature, humidity)
    
    st.success("✅ Analysis Completed Successfully!")
    
    # Output Section
    st.markdown('<div class="output-section">', unsafe_allow_html=True)
    st.subheader("📊 Analysis Results")
    st.markdown(f"<div style='color: #2E8B57; font-size: 1.1em; line-height: 1.6;'>{result.raw}</div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown('<div class="footer">', unsafe_allow_html=True)
st.markdown("---")
st.markdown("**Livestock Health & Optimization Advisor** (Owner- Shreya Ghadge) | Developed for Educational Purposes")
st.markdown('</div>', unsafe_allow_html=True)
