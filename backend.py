"""
Backend module for Farmer's AI Assistant
Handles OpenAI API integration and prompt generation
"""

import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


def get_gpt_recommendation(prompt, system_message):
    """Get recommendation from GPT API"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}\n\nPlease check your OpenAI API key in the .env file."


def build_crop_prompt(soil_type, ph_level, farm_size, previous_crop, climate, 
                      rainfall, temperature, humidity, season, water_availability):
    """Build detailed prompt for crop recommendation"""
    prompt = f"""
I am a farmer with the following conditions:

**Soil & Land Information:**
- Soil Type: {soil_type}
- Soil pH Level: {ph_level}
- Farm Size: {farm_size} acres
- Previous Crop: {previous_crop if previous_crop else "None"}

**Climate & Weather:**
- Climate Zone: {climate}
- Average Annual Rainfall: {rainfall} mm
- Average Temperature: {temperature}°C
- Average Humidity: {humidity}%
- Planting Season: {season}

**Resources:**
- Water Availability: {water_availability}

Based on these conditions, please recommend the BEST crop I should grow. Provide:
1. The recommended crop name
2. Why this crop is ideal for my conditions (2-3 key reasons)
3. 3-5 practical tips for successful cultivation and maximum yield
"""
    return prompt


def build_fertilizer_prompt(crop_grown, growth_stage, soil_type, soil_ph, 
                           nitrogen, phosphorus, potassium, organic_matter, 
                           soil_issues, budget):
    """Build detailed prompt for fertilizer recommendation"""
    issues_text = ", ".join(soil_issues) if soil_issues else "None reported"
    
    prompt = f"""
I am growing **{crop_grown}** with the following conditions:

**Crop Information:**
- Crop: {crop_grown}
- Growth Stage: {growth_stage}

**Soil Conditions:**
- Soil Type: {soil_type}
- Soil pH: {soil_ph}
- Organic Matter: {organic_matter}%

**Current Nutrient Levels (0-100 scale):**
- Nitrogen (N): {nitrogen}
- Phosphorus (P): {phosphorus}
- Potassium (K): {potassium}

**Additional Information:**
- Soil Issues: {issues_text}
- Budget: {budget}

Based on these conditions, please recommend:
1. **2-3 specific fertilizer types** (with NPK ratios if applicable) suitable for my crop and current growth stage
2. **Application methods and timing** for each fertilizer
3. **Dosage guidelines** (per acre or per plant)
4. **Additional tips** for optimal nutrient management and soil health
"""
    return prompt


def get_crop_system_message():
    """Returns system message for crop recommendation"""
    return """You are an expert agricultural advisor with deep knowledge of crops, soil science, and farming practices worldwide. 
Provide practical, actionable recommendations based on the farmer's specific conditions. 
Be specific about crop varieties when relevant. Focus on realistic and profitable options."""


def get_fertilizer_system_message():
    """Returns system message for fertilizer recommendation"""
    return """You are an expert agricultural scientist specializing in soil fertility and fertilizer management. 
Provide specific, practical fertilizer recommendations with clear application instructions.
Consider the crop's nutritional requirements, current soil nutrient levels, and growth stage.
Recommend both organic and inorganic options when appropriate. Be specific about product types and NPK ratios."""
