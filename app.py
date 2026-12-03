
import streamlit as st
from assistant import grammar_assistant
from pypdf import PdfReader
from docx import Document
from io import BytesIO

st.set_page_config(
    page_title="AI Grammar Assistant",
    page_icon="✍️",
    layout="centered"
)
st.title("AI Grammar Correction Assistant")

st.write("Improve your writing with AI-powered grammar correction.")

def create_word_document(text):

    doc = Document()
    doc.add_heading("Corrected Document", level=1)

    doc.add_paragraph(text)

    file_stream = BytesIO()
    doc.save(file_stream)

    file_stream.seek(0)

    return file_stream
st.set_page_config(
    page_title="AI Grammar Assistant",
    layout="centered"
)

uploaded_file = st.file_uploader(
    "Upload a document",
    type=["pdf", "docx", "txt"]
)

document_text = ""

if uploaded_file is not None:

    if uploaded_file.name.endswith(".pdf"):
        pdf = PdfReader(uploaded_file)
        document_text = "\n".join(
            page.extract_text() or "" for page in pdf.pages
        )

    elif uploaded_file.name.endswith(".docx"):
        doc = Document(uploaded_file)
        document_text = "\n".join(
            paragraph.text for paragraph in doc.paragraphs
        )

    elif uploaded_file.name.endswith(".txt"):
        document_text = uploaded_file.getvalue().decode("utf-8")

    st.success("Document uploaded successfully!")

user_text = st.text_area(
    "Enter your text or upload a document",
    value=document_text,
    placeholder="Type your sentences here..."
)

tone = st.selectbox(
    "Choose your writing tone",
    ["Formal", "Informal", "Professional", "Simple English"]
)
language = st.selectbox(
    "Choose your language",
    ["English", "Hindi", "Telugu"]
)

if st.button("Correct My Text", use_container_width=True):

    if user_text.strip():

        with st.spinner("Analyzing your text..."):

            try:
                result = grammar_assistant(user_text, tone, language)

                st.subheader("Correction Results")
                with st.container(border=True):
                    st.markdown(result)

                word_file = create_word_document(result)

                st.download_button(
                    label="Download Corrected Word Document",
                    data=word_file,
                    file_name="corrected_document.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter some text.")
