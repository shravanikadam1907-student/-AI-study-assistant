# -AI-study-assistant
import streamlit as st
from google import genai

st.title("My Study Assistant")
key = st.text_input("API key", type="password")
question = st.text_area("Ask your doubt")

if st.button("Explain") and key and question:
    client = genai.Client(api_key=key)
    reply = client.models.generate_content(
        model="gemini-3.6-flash",  # the cook
        contents="Explain simply with a real-life example: " + question,
    )
    st.write(reply.text)
