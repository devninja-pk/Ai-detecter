import json
import requests
import streamlit as st

st.set_page_config(
    page_title="AI vs Human Detector",
    page_icon=":brain:",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 15% 20%, #fef3c7 0%, #fff7ed 35%, #f1f5f9 100%);
    }

    .hero {
        background: linear-gradient(125deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 20px 40px rgba(15, 23, 42, 0.24);
        border: 1px solid rgba(148, 163, 184, 0.3);
    }

    .hero h1 {
        font-size: 2.2rem;
        margin-bottom: 0.5rem;
        font-weight: 800;
    }

    .hero p {
        color: #cbd5e1;
        margin: 0;
        max-width: 680px;
    }

    .metric-card {
        background: rgba(248, 250, 252, 0.92);
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 1rem 1.2rem;
        text-align: center;
        box-shadow: 0 8px 20px rgba(30, 41, 59, 0.08);
    }

    .metric-card h3 {
        margin: 0;
        color: #0f172a;
        font-size: 1.4rem;
        font-weight: 700;
    }

    .metric-card p {
        margin: 0.25rem 0 0;
        color: #475569;
        font-size: 0.9rem;
    }

    .section-title {
        color: #0f172a;
        font-size: 1.2rem;
        font-weight: 700;
        margin: 0.5rem 0 0.8rem;
    }

    .result-box {
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid #cbd5e1;
        background: #ffffff;
        color: #0f172a;
        box-shadow: 0 6px 15px rgba(15, 23, 42, 0.07);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class='hero'>
        <h1>AI vs Human Text Detector</h1>
        <p>
            Paste any text and instantly classify whether it appears AI-generated or human-written.
            Frontend is API-ready so you can directly plug in your FastAPI prediction endpoint.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

m1, m2, m3 = st.columns(3)
with m1:
    st.markdown("""<div class='metric-card'><h3>Fast</h3><p>Single-click prediction</p></div>""", unsafe_allow_html=True)
with m2:
    st.markdown("""<div class='metric-card'><h3>Clean UI</h3><p>Landing page style layout</p></div>""", unsafe_allow_html=True)
with m3:
    st.markdown("""<div class='metric-card'><h3>API Ready</h3><p>Works with your `/predict` route</p></div>""", unsafe_allow_html=True)

st.write("")

left, right = st.columns([1.2, 1])

with left:
    st.markdown("<div class='section-title'>Input Text</div>", unsafe_allow_html=True)
    input_text = st.text_area(
        "Enter text to classify",
        height=220,
        placeholder="Type or paste text here...",
        label_visibility="collapsed",
    )

with right:
    st.markdown("<div class='section-title'>API Settings</div>", unsafe_allow_html=True)
    api_base_url = st.text_input(
        "FastAPI Base URL",
        value="http://127.0.0.1:8000",
        help="Example: http://127.0.0.1:8000",
    )

    endpoint = st.text_input(
        "Prediction Endpoint",
        value="/predict",
        help="Your FastAPI prediction route",
    )

    st.caption("Request body format: { \"text\": \"...\" }")

predict_btn = st.button("Predict", type="primary", use_container_width=True)

if predict_btn:
    if not input_text.strip():
        st.warning("Please enter some text before prediction.")
    else:
        url = f"{api_base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        payload = {"text": input_text}

        try:
            response = requests.post(url, json=payload, timeout=20)
            response.raise_for_status()
            data = response.json()

            st.markdown("<div class='section-title'>Prediction Result</div>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class='result-box'>
                    <strong>Output:</strong> {data.get('prediction', 'No prediction field found')}<br>
                    <strong>Full Response:</strong><br>
                    <pre>{json.dumps(data, indent=2)}</pre>
                </div>
                """,
                unsafe_allow_html=True,
            )
        except requests.exceptions.RequestException as exc:
            st.error(f"API request failed: {exc}")
        except ValueError:
            st.error("API did not return valid JSON.")

st.write("")
st.caption("Run with: streamlit run streamlit_app.py")
