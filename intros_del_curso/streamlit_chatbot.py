from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os
import streamlit as st



# configurar la pagina de la aplicacion

st.set_page_config(
    page_title="Chatbot con OpenAI",
    page_icon="🤖")
st.title("Chatbot con OpenAI y LangChain")
st.markdown("""
Esta aplicación es un chatbot simple que utiliza el modelo GPT-5-Nano de OpenAI a través de LangChain.
""")
st.chat_input("Escribe tu mensaje y presiona Enter para chatear con el bot.")



# configurar langchain con openai
load_dotenv()
chat_model = ChatOpenAI(model="gpt-5-nano", temperature=0.7)

