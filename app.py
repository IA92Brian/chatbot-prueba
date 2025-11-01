import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

st.set_page_config(page_title="Chatbot con IA", page_icon="💬", layout="centered")

try:
    load_dotenv()
    API_KEY = os.getenv("GROQ_API_KEY")
except:
    API_KEY = st.secrets["GROQ_API_KEY"]

os.environ["GROQ_API_KEY"] = API_KEY
client = Groq()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

SYSTEM_PROMPT = "Eres un asistente virtual amable y experto en diversos temas."

st.title("🤖 Chatbot IA - Demo")
st.write("Puedes hacer preguntas y el chatbot responderá usando un modelo de lenguaje.")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Escribe tu pregunta aquí...")

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    messages = []
    if SYSTEM_PROMPT:
        messages.append({"role": "system", "content": SYSTEM_PROMPT})
    messages.extend(st.session_state.chat_history)
    
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.7,
        )
        respuesta_texto = response.choices[0].message.content
    except Exception as e:
        respuesta_texto = f"Lo siento, ocurrió un error al llamar a la API: {e}"
    
    with st.chat_message("assistant"):
        st.markdown(respuesta_texto)
    
    st.session_state.chat_history.append({"role": "assistant", "content": respuesta_texto})