import streamlit as st
from PIL import Image
import pytesseract
import subprocess

st.set_page_config(page_title="UML → SQL", layout="centered")

st.title("UML Image → SQL Generator")

uploaded_file = st.file_uploader("Upload UML Diagram Image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Diagram", use_column_width=True)

    text = pytesseract.image_to_string(image)

    st.subheader("Extracted UML Text")
    st.code(text)

    if st.button("Generate SQL"):
        with st.spinner("Generating SQL with Ollama..."):
            prompt = f"""
You are a database expert.

Convert this UML class diagram into SQL.

Rules:
- Add PRIMARY KEY
- Add FOREIGN KEY if needed
- Use proper SQL types

Diagram:
{text}

SQL:
"""

            result = subprocess.run(
                ["ollama", "run", "mistral"],
                input=prompt.encode(),
                capture_output=True
            )

            sql_output = result.stdout.decode()

            st.subheader("Generated SQL")
            st.code(sql_output, language="sql")

            st.download_button("Download SQL", sql_output, file_name="schema.sql")
