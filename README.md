# 🌾 Farmer's AI Assistant

An AI-powered tool to help farmers choose the best crops and fertilizers based on their specific farming conditions. Built with Streamlit and powered by OpenAI GPT.

## Features

### 🌱 Crop Recommendation
- Input farm parameters (soil type, climate, rainfall, temperature, humidity, pH, etc.)
- Get AI-powered crop recommendations
- Receive detailed reasons why the crop is suitable
- Get practical tips for successful cultivation and maximum yield

### 🧪 Fertilizer Recommendation
- Input crop and soil nutrient information
- Get 2-3 specific fertilizer recommendations
- Receive application methods, timing, and dosage guidelines
- Get tips for optimal nutrient management

## Setup Instructions

### 1. Clone or Download the Project
```powershell
cd "D:\Projects\farner crop and fertizers recommendation"
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Get OpenAI API Key
1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Create a new API key
4. Copy the API key

### 4. Configure Environment Variables
1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```
2. Open `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key:
   ```
   OPENAI_API_KEY=sk-...your-actual-key...
   ```

### 5. Run the Application
```powershell
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage Guide

### Crop Recommendation
1. Navigate to the "🌱 Crop Recommendation" tab
2. Fill in your farm parameters:
   - Soil type and pH level
   - Climate zone and weather conditions
   - Water availability
   - Farm size and previous crop
3. Click "Get Crop Recommendation 🌾"
4. Review the AI-generated recommendation with reasons and tips

### Fertilizer Recommendation
1. Navigate to the "🧪 Fertilizer Recommendation" tab
2. Enter your crop and soil information:
   - Crop name and growth stage
   - Current nutrient levels (N, P, K)
   - Soil conditions and issues
   - Budget range
3. Click "Get Fertilizer Recommendation 🧪"
4. Review specific fertilizer recommendations with application guidelines

## Project Structure
```
farner crop and fertizers recommendation/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .env                  # Your API keys (create this, not tracked in git)
└── README.md             # This file
```

## Important Notes

- **API Costs**: OpenAI API usage incurs costs. Monitor your usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage)
- **Security**: Never commit your `.env` file with real API keys to version control
- **Accuracy**: AI recommendations should be validated with local agricultural experts
- **Soil Testing**: Always conduct professional soil tests for accurate nutrient assessment

## Technologies Used

- **Streamlit** - Web application framework
- **OpenAI GPT-3.5** - AI-powered recommendations
- **Python-dotenv** - Environment variable management

## Troubleshooting

### "Error: OpenAI API key not found"
- Make sure you created `.env` file from `.env.example`
- Verify your API key is correct and active
- Check that `.env` file is in the project root directory

### "Module not found" errors
- Run `pip install -r requirements.txt` again
- Make sure you're using Python 3.8 or higher

### Blank page or app not loading
- Check terminal for error messages
- Ensure all dependencies are installed
- Try restarting Streamlit

## Future Enhancements

- [ ] Add weather API integration for real-time conditions
- [ ] Save recommendation history
- [ ] Export recommendations as PDF
- [ ] Add multi-language support
- [ ] Include crop disease detection
- [ ] Market price integration

## License

This project is for educational and agricultural assistance purposes.

## Support

For issues or questions:
- Check OpenAI API status: https://status.openai.com/
- Review Streamlit documentation: https://docs.streamlit.io/

---

💚 **Built to help farmers make informed decisions for sustainable agriculture** 🌾
