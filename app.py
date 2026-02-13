import streamlit as st
import tempfile
from text_detector import analyze_text
from image_detector import analyze_image

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI Content Detector",
    page_icon="🤖",
    layout="centered"
)

# ---------- CYBERPUNK STYLE ----------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}

/* Title */
h1 {
    text-align: center;
    font-size: 3rem;
    background: linear-gradient(90deg, #ff00cc, #00f5ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle text */
p {
    color: #bbbbbb;
}

/* Input areas */
textarea {
    background-color: #1a1a2e !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #ff00cc !important;
}

/* Dropdown */
div[data-baseweb="select"] > div {
    background-color: #1a1a2e !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #00f5ff !important;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #ff00cc, #3333ff);
    color: white;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 25px;
    border: none;
    box-shadow: 0 0 15px #ff00cc;
    transition: 0.3s;
}

.stButton>button:hover {
    box-shadow: 0 0 25px #00f5ff;
    transform: scale(1.05);
}

/* Success / Info Boxes */
div.stAlert {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("AI-Generated Content Detector (Text & Image)")
st.markdown("<p style='text-align:center;'>Neural-powered AI detection engine</p>", unsafe_allow_html=True)
st.markdown("<hr style='border:1px solid #ff00cc;'>", unsafe_allow_html=True)

# ---------- INPUT TYPE ----------
option = st.selectbox("Choose Input Type", ["Text", "Image"])

# ---------- TEXT DETECTION ----------
if option == "Text":
    text = st.text_area("Enter text to analyze")

    if st.button("Analyze Text"):
        if text.strip() == "":
            st.warning("⚠ Please enter some text")
        else:
            result, score = analyze_text(text)

            st.markdown(f"""
            <div style="
                background:#1a1a2e;
                padding:25px;
                border-radius:15px;
                text-align:center;
                border:1px solid #00f5ff;
                box-shadow:0 0 20px #00f5ff;
                color:#00f5ff;
                font-size:20px;">
                🤖 {result}<br><br>
                Confidence Score: {score}%
            </div>
            """, unsafe_allow_html=True)

# ---------- IMAGE DETECTION ----------
elif option == "Image":
    uploaded_image = st.file_uploader(
        "Upload Image", type=["jpg", "jpeg", "png"]
    )

    if uploaded_image:
        st.image(uploaded_image, caption="Uploaded Image", use_column_width=True)

        if st.button("Analyze Image"):
            with tempfile.NamedTemporaryFile(delete=False) as temp_file:
                temp_file.write(uploaded_image.read())
                temp_path = temp_file.name

            result, score = analyze_image(temp_path)

            st.markdown(f"""
            <div style="
                background:#1a1a2e;
                padding:25px;
                border-radius:15px;
                text-align:center;
                border:1px solid #ff00cc;
                box-shadow:0 0 20px #ff00cc;
                color:#ff00cc;
                font-size:20px;">
                🖼 {result}<br><br>
                Image Truth Score: {score}%
            </div>
            """, unsafe_allow_html=True)
