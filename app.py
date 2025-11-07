"""
Frontend for Farmer's AI Assistant - Streamlit UI
Clean two-file architecture: this file is UI-only.
"""

import os
import streamlit as st
from backend import (
    get_gpt_recommendation,
    build_crop_prompt,
    build_fertilizer_prompt,
    get_crop_system_message,
    get_fertilizer_system_message
)

st.set_page_config(page_title="Farmer's AI Assistant", page_icon="🌾", layout="wide")

st.markdown("""
    <style>
    /* Hero banner */
    .hero {
        background: linear-gradient(90deg, #e8f5e9 0%, #f1f8e9 100%);
        border: 1px solid #c8e6c9;
        padding: 1.25rem 1.5rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    .main-header {font-size: 2.2rem; color: #2E7D32; margin: 0;}
    .sub-header {font-size: 1.05rem; color: #558B2F; margin-top: 0.25rem;}

    /* Card-like sections */
    .card {
        background-color: #FFFFFF;
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 1.25rem;
        box-shadow: 0 1px 2px rgba(0,0,0,0.04);
        margin-top: .5rem;
    }
    .recommendation-box {background-color: #E8F5E9; padding: 1.5rem; border-radius: 12px; border-left: 6px solid #4CAF50; margin: 1rem 0;}
    .tip-box {background-color: #FFF9C4; padding: 1rem; border-radius: 10px; border-left: 5px solid #FBC02D; margin: 0.5rem 0;}

    /* Buttons */
    .stButton>button {border-radius: 100px; padding: .5rem 1.25rem; font-weight: 600;}
    </style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="hero"><h1 class="main-header">🌾 Farmer\'s AI Assistant</h1>'
    '<p class="sub-header">AI-powered tool to help you choose the best crops and fertilizers</p></div>',
    unsafe_allow_html=True,
)

# Sidebar: About + status
with st.sidebar:
    st.markdown("### 🌿 About")
    st.write("Smart, GPT-powered guidance for crop selection and fertilizer planning.")
    st.divider()
    api_ok = bool(os.getenv("OPENAI_API_KEY"))
    st.markdown("#### API status")
    if api_ok:
        st.success("OpenAI API key detected")
    else:
        st.warning("OpenAI API key missing. Add it to `.env`.")
    st.divider()
    st.markdown("#### Quick tips")
    st.caption("• Use realistic ranges for rainfall, temperature, and pH.")
    st.caption("• For fertilizers, include growth stage and consider budget.")

tab1, tab2 = st.tabs(["🌱 Crop Recommendation", "🧪 Fertilizer Recommendation"])

with tab1:
    st.header("Crop Recommendation")
    st.write("Answer the questions below to get AI-powered crop suggestions tailored to your farm.")

    with st.form("crop_form"):
        col1, col2 = st.columns(2)
        with col1:
            soil_type = st.selectbox(
                "Soil Type",
                ["Sandy", "Loamy", "Clay", "Silty", "Peaty", "Chalky", "Red Soil", "Black Soil"],
                help="Choose the dominant soil texture on your farm.",
            )
            climate = st.selectbox(
                "Climate Zone",
                ["Tropical", "Subtropical", "Temperate", "Arid", "Semi-Arid", "Mediterranean", "Continental"],
                help="General climate category for your region.",
            )
            rainfall = st.slider("Average Annual Rainfall (mm)", 0, 3000, 800, 50)
            temperature = st.slider("Average Temperature (°C)", -10, 50, 25, 1)

        with col2:
            humidity = st.slider("Average Humidity (%)", 0, 100, 60, 5)
            ph_level = st.slider("Soil pH Level", 3.0, 10.0, 6.5, 0.1)
            farm_size = st.number_input("Farm Size (acres)", min_value=0.1, value=5.0, step=0.5)
            water_availability = st.selectbox("Water Availability", ["Abundant", "Moderate", "Limited", "Scarce"])

        season = st.selectbox("Planting Season", ["Spring", "Summer", "Monsoon/Rainy", "Autumn", "Winter"])
        with st.expander("Why we ask for these inputs"):
            st.caption("Soil and climate drive crop suitability. Water access and season decide timing and risk.")

        previous_crop = st.text_input("Previous Crop (if any)", placeholder="e.g., Wheat, Rice, None")
        submit_crop = st.form_submit_button("Get Crop Recommendation 🌾")

    if submit_crop:
        with st.spinner("Analyzing your farm conditions with AI..."):
            prompt = build_crop_prompt(
                soil_type, ph_level, farm_size, previous_crop, climate,
                rainfall, temperature, humidity, season, water_availability,
            )
            system_message = get_crop_system_message()
            recommendation = get_gpt_recommendation(prompt, system_message)

        st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
        st.markdown("### 🌾 AI Recommendation")
        st.markdown(recommendation)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="tip-box">', unsafe_allow_html=True)
        st.markdown("💡 **Pro Tip:** Always consult with local agricultural extension services for region-specific advice and market conditions.")
        st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.header("Fertilizer Recommendation")
    st.write("Provide information about your crop and soil to get fertilizer recommendations:")

    with st.form("fert_form"):
        col1, col2 = st.columns(2)
        with col1:
            crop_grown = st.text_input("Crop Being Grown", placeholder="e.g., Wheat, Rice, Tomato, Corn")
            growth_stage = st.selectbox(
                "Current Growth Stage",
                ["Seedling/Germination", "Vegetative Growth", "Flowering", "Fruiting/Grain Filling", "Maturity/Harvest"],
            )
            soil_type_fert = st.selectbox(
                "Soil Type",
                ["Sandy", "Loamy", "Clay", "Silty", "Peaty", "Chalky", "Red Soil", "Black Soil"],
                key="soil_fert",
            )
            soil_ph_fert = st.slider("Soil pH Level", 3.0, 10.0, 6.5, 0.1, key="ph_fert")

        with col2:
            nitrogen = st.slider("Current Nitrogen Level", 0, 100, 50, 5, help="0-100 scale (Low to High)")
            phosphorus = st.slider("Current Phosphorus Level", 0, 100, 50, 5, help="0-100 scale (Low to High)")
            potassium = st.slider("Current Potassium Level", 0, 100, 50, 5, help="0-100 scale (Low to High)")
            organic_matter = st.slider("Organic Matter Content (%)", 0, 15, 3, 1)

        soil_issues = st.multiselect(
            "Any Soil Issues? (Select all that apply)",
            ["None", "Poor Drainage", "Compaction", "Salinity", "Nutrient Deficiency", "Pest/Disease History", "Low Organic Matter"],
        )
        budget = st.selectbox("Budget Range", ["Low Budget", "Moderate Budget", "High Budget/Commercial"])

        submit_fert = st.form_submit_button("Get Fertilizer Recommendation 🧪")

    if submit_fert:
        if not crop_grown:
            st.error("Please enter the crop you are growing!")
        else:
            with st.spinner("Analyzing soil nutrients with AI..."):
                prompt = build_fertilizer_prompt(
                    crop_grown, growth_stage, soil_type_fert, soil_ph_fert,
                    nitrogen, phosphorus, potassium, organic_matter,
                    soil_issues, budget,
                )
                system_message = get_fertilizer_system_message()
                recommendation = get_gpt_recommendation(prompt, system_message)

            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown("### 🧪 AI Fertilizer Recommendation")
            st.markdown(recommendation)
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown('<div class="tip-box">', unsafe_allow_html=True)
            st.markdown(
                """
💡 **Important Reminders:**
- Always conduct a soil test before applying fertilizers for accurate nutrient assessment
- Follow manufacturer's instructions for commercial fertilizers
- Consider organic alternatives like compost, vermicompost, and green manure
- Avoid over-fertilization which can damage crops and pollute groundwater
                """
            )
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>🌾 Farmer's AI Assistant | Powered by OpenAI GPT | Built with Streamlit</p>
    <p style='font-size: 0.9rem;'>💚 Helping farmers make informed decisions for sustainable agriculture</p>
</div>
""", unsafe_allow_html=True)
