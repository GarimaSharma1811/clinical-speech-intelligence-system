import streamlit as st
import os

from utils.transcription import transcribe_audio
from utils.correction import correct_medical_terms
from utils.medical_nlp import extract_medical_entities
from utils.summarizer import generate_summary
from utils.pdf_report import generate_pdf
from utils.evaluation import calculate_wer
from utils.tts import speak_summary

st.set_page_config(
    page_title="Clinical Speech Intelligence",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color: #06142E;
    color: white;
}

html, body, [class*="css"]  {
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

.main-title {
    text-align: center;
    font-size: 60px;
    font-weight: 800;
    color: #ffffff;
    margin-top: 10px;
    margin-bottom: 10px;
}

.sub-title {
    text-align: center;
    font-size: 22px;
    color: #dbeafe;
    margin-bottom: 40px;
}

[data-testid="stSidebar"] {
    background-color: #0F3460;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

section[data-testid="stFileUploader"] {
    background-color: rgba(255,255,255,0.06);
    padding: 20px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.08);
}

.card {
    background-color: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 25px;
    border: 1px solid rgba(255,255,255,0.05);
    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
}

.section-title {
    font-size: 32px;
    font-weight: 700;
    margin-bottom: 15px;
    color: #ffffff;
}

.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 600;
}

.stButton>button:hover {
    background-color: #1d4ed8;
}

.stDownloadButton>button {
    background-color: #0f766e;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 600;
}

textarea {
    background-color: rgba(255,255,255,0.06) !important;
    color: white !important;
    border-radius: 12px !important;
}

[data-testid="stMetric"] {
    background-color: rgba(255,255,255,0.05);
    padding: 18px;
    border-radius: 15px;
    text-align: center;
}

.stSuccess {
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #dbeafe;
    font-size: 15px;
    margin-top: 40px;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

with st.sidebar:

    st.markdown("""
    <div style='font-size:36px;
    font-weight:800;
    margin-bottom:30px;'>

    Project Information

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### Features

    - Speech Recognition  
    - Medical NLP  
    - Clinical Summarization  
    - Speech Synthesis  
    - WER Evaluation  
    """)

    st.write("---")

    st.markdown("""
    ### Technologies Used

    - Whisper ASR  
    - Streamlit  
    - spaCy NLP  
    - Python  
    - Text-to-Speech  
    """)

st.markdown("""
<div class="main-title">
Clinical Speech Intelligence System
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="sub-title">
AI-Powered Multilingual Healthcare Speech Understanding Framework
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload Clinical Audio",
    type=["wav", "mp3", "mp4", "ogg"]
)

if uploaded_file is not None:

    save_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(save_path, "wb") as f:

        f.write(uploaded_file.getbuffer())

    st.success("Audio uploaded successfully.")

    with st.spinner("Processing audio..."):

        transcript = transcribe_audio(save_path)

    st.markdown("""
    <div class="card">
    <div class="section-title">
    Raw Transcript
    </div>
    """, unsafe_allow_html=True)

    st.write(transcript)

    st.markdown("</div>", unsafe_allow_html=True)

    corrected_text, corrections = correct_medical_terms(
        transcript
    )

    st.markdown("""
    <div class="card">
    <div class="section-title">
    Corrected Transcript
    </div>
    """, unsafe_allow_html=True)

    st.write(corrected_text)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <div class="section-title">
    Medical Corrections
    </div>
    """, unsafe_allow_html=True)

    if len(corrections) > 0:

        for wrong, correct in corrections:

            st.write(f"{wrong} → {correct}")

    else:

        st.write("No corrections required.")

    st.markdown("</div>", unsafe_allow_html=True)

    medical_terms = extract_medical_entities(
        corrected_text
    )

    st.markdown("""
    <div class="card">
    <div class="section-title">
    Extracted Medical Terms
    </div>
    """, unsafe_allow_html=True)

    st.write(medical_terms)

    st.markdown("</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Medical Terms Detected",
            len(medical_terms)
        )

    with col2:

        st.metric(
            "Corrections Made",
            len(corrections)
        )

    summary = generate_summary(
        corrected_text,
        medical_terms
    )

    st.markdown("""
    <div class="card">
    <div class="section-title">
    Clinical Summary
    </div>
    """, unsafe_allow_html=True)

    st.text(summary)

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Play Audio Summary"):

        speak_summary(summary)

    pdf_path = os.path.join(
        "outputs",
        "clinical_report.pdf"
    )

    generate_pdf(summary, pdf_path)

    with open(pdf_path, "rb") as pdf_file:

        st.download_button(
            label="Download Clinical Report",
            data=pdf_file,
            file_name="clinical_report.pdf",
            mime="application/pdf"
        )

    st.markdown("""
    <div class="card">
    <div class="section-title">
    WER Evaluation
    </div>
    """, unsafe_allow_html=True)

    audio_name = os.path.splitext(
        uploaded_file.name
    )[0]

    ground_truth_path = os.path.join(
        "dataset",
        "transcripts",
        f"{audio_name}.txt"
    )

    if os.path.exists(ground_truth_path):

        with open(
            ground_truth_path,
            "r",
            encoding="utf-8"
        ) as f:

            reference = f.read()

        st.text_area(
            "Ground Truth Transcript",
            reference,
            height=150
        )

        raw_wer = calculate_wer(
            reference,
            transcript
        )

        corrected_wer = calculate_wer(
            reference,
            corrected_text
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Raw WER",
                f"{raw_wer}%"
            )

        with col2:

            st.metric(
                "Corrected WER",
                f"{corrected_wer}%"
            )

        improvement = raw_wer - corrected_wer

        st.success(
            f"WER Improved by {round(improvement, 2)}%"
        )

    else:

        st.warning(
            "Ground truth transcript not found."
        )

    st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

st.markdown("""
<div class="footer">

Developed using Whisper ASR, Medical NLP, and Streamlit

</div>
""", unsafe_allow_html=True)

