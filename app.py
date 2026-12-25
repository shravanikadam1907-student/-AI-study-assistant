# -AI-study-assistant
import streamlit as st
from google import genai

st.title("My Study Assistant")
key = st.text_input("API key", type="password")

# notebook to remember the chat
if "chat" not in st.session_state:
    st.session_state.chat = []

# show old messages
for role, text in st.session_state.chat:
    st.chat_message(role).markdown(text)

question = st.chat_input("Ask your doubt")

if question:
    if not key:
        st.warning("Enter your API key first")
        st.stop()

    st.chat_message("user").markdown(question)
    past = "\n".join(f"{r}: {t}" for r, t in st.session_state.chat)

    prompt = f"""Explain very simply with real-life examples.
Use Python for code.
Old chat: {past}
New question: {question}"""

    try:
        client = genai.Client(api_key=key)
        reply = client.models.generate_content(
            model="gemini-3.8-flash", contents=prompt
        )
        st.chat_message("assistant").markdown(reply.text)
        st.session_state.chat.append(("user", question))
        st.session_state.chat.append(("assistant", reply.text))
    except Exception as e:
        st.error(f"Something went wrong: {e}")
