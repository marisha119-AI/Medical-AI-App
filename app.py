import streamlit as st
from PyPDF2 import PdfReader
import re

# ===============================
# Page Configuration
# ===============================
st.set_page_config(
    page_title="Medical AI Assistant",
    page_icon="🩺",
    layout="centered"
)

# ===============================
# Title & Description
# ===============================
st.markdown(
    "<h1 style='text-align:center;color:#1E90FF;'>🩺 Medical AI Assistant</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Analyze medical PDF reports using Python (Offline AI)</p>",
    unsafe_allow_html=True
)

st.divider()

# ===============================
# Sidebar
# ===============================
st.sidebar.header("ℹ️ About This App")
st.sidebar.write(
    """
    This application analyzes **medical PDF documents**
    using Python-based NLP techniques.

    ⚠️ **Educational purpose only**  
    ❌ Not a medical diagnosis tool
    """
)

# ===============================
# PDF Upload
# ===============================
uploaded_file = st.file_uploader(
    "📄 Upload Medical PDF",
    type="pdf"
)

# ===============================
# Helper Functions
# ===============================
def extract_text_from_pdf(pdf):
    reader = PdfReader(pdf)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + " "
    return text


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def generate_summary(text):
    sentences = text.split(".")
    summary_sentences = sentences[:5]
    return ". ".join(summary_sentences) + "."


def answer_question(text, question):
    sentences = text.split(".")
    keywords = question.lower().split()

    for sentence in sentences:
        for word in keywords:
            if word in sentence.lower():
                return sentence.strip()

    return "❌ Answer not found in the document."

# ===============================
# Main Logic
# ===============================
pdf_text = ""

if uploaded_file:
    pdf_text = extract_text_from_pdf(uploaded_file)
    pdf_text = clean_text(pdf_text)
    st.success("✅ PDF uploaded and processed successfully!")

option = st.radio(
    "Choose an option:",
    ["📌 Generate Medical Summary", "❓ Ask a Question"]
)

# ===============================
# Summary Section
# ===============================
if option == "📌 Generate Medical Summary":
    if st.button("Generate Summary"):
        if not pdf_text:
            st.warning("⚠️ Please upload a PDF first")
        else:
            summary = generate_summary(pdf_text)
            st.subheader("📄 Medical Summary")
            st.write(summary)

# ===============================
# Question Answering Section
# ===============================
if option == "❓ Ask a Question":
    question = st.text_input("Enter your question from the document:")
    if st.button("Get Answer"):
        if not pdf_text:
            st.warning("⚠️ Please upload a PDF first")
        elif question.strip() == "":
            st.warning("⚠️ Please enter a question")
        else:
            answer = answer_question(pdf_text, question)
            st.subheader("🧠 AI Answer")
            st.write(answer)

# ===============================
# Footer
# ===============================
st.divider()

st.markdown(
    """
    <p style="text-align:center;">
        👩‍💻 Created by <b>Marisha</b><br>
        📂 Project: Medical AI App (Offline)
    </p>
    """,
    unsafe_allow_html=True
)
