import streamlit as st
import requests
import time

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Detector Pro",
    page_icon="🧠",
    layout="centered"
)

# --- Custom Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
    }
    .result-box {
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.title("⚙️ Settings")
    api_url = st.text_input("FastAPI URL", value="http://localhost:8000/predict")
    st.info("Ye tool text analysis karke batata hai ki content AI (ChatGPT) ne likha hai ya Human ne.")
    st.markdown("---")
    st.write("🛠 **Tech Stack:**")
    st.code("FastAPI\nStreamlit\nTransformers/ML")

# --- Main UI ---
st.title("🤖 AI vs Human Content Detection")
st.subheader("Apna content yahan check karein")

# Input area
content = st.text_area(
    "Paste your text below (Minimum 50 words recommended for better accuracy):",
    height=250,
    placeholder="Once upon a time..."
)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    analyze_btn = st.button("Analyze Content ✨")

if analyze_btn:
    if not content.strip():
        st.warning("Bhai, kuch likha toh hai nahi! Text paste karo pehle.")
    else:
        with st.spinner('Model scan kar raha hai, thoda sabr rakhein...'):
            try:
                # API Call to FastAPI
                payload = {"text": content}
                response = requests.post(api_url, json=payload)
                
                if response.status_code == 200:
                    res_data = response.json()
                    
                    # Assume API returns: {"prediction": "AI", "confidence": 0.95}
                    label = res_data.get("prediction", "Unknown")
                    score = res_data.get("confidence", 0)
                    
                    st.markdown("---")
                    
                    # Logic to show results based on prediction
                    if label.lower() == "ai" or "ai" in label.lower():
                        st.error(f"### 🚩 Result: AI Generated")
                        st.progress(score)
                        st.write(f"Confidence: **{score*100:.1f}%**")
                    else:
                        st.success(f"### ✅ Result: Human Written")
                        st.progress(score)
                        st.write(f"Confidence: **{score*100:.1f}%**")
                    
                    # Details Expander
                    with st.expander("Detailed Analysis"):
                        st.write(f"Text Length: {len(content)} characters")
                        st.write(f"Status: API Response Successful")
                        
                else:
                    st.error(f"Backend se connection nahi ho paya. Error Code: {response.status_code}")
                    
            except Exception as e:
                st.error(f"Connection Error: Kya FastAPI server chalu hai? \nDetails: {e}")

# --- Footer ---
st.markdown("---")
st.caption("AI Content Detector v1.0 | Made for high accuracy detection")