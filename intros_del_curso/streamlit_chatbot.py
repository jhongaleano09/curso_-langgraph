from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os
import streamlit as st

# importar PromptTemplate
from langchain_core.prompts import PromptTemplate


# configurar la pagina de la aplicacion

st.set_page_config(
    page_title="Chatbot con OpenAI",
    page_icon="🤖")
st.title("Chatbot con OpenAI y LangChain")
st.markdown("""
Esta aplicación es un chatbot simple que utiliza el modelo GPT-5-Nano de OpenAI a través de LangChain.
""")


# anadir site bar para temperaturas
with st.sidebar:
    st.title("Configuración ")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox(
        "Modelo",
        ["gpt-5-nano", "gpt-5-mini", "gpt-4.1-nano"])

# configurar langchain con openai, usar siempre gpt-5-nano como modelo, no cambiar modelo
load_dotenv()
chat_model = ChatOpenAI(model=model_name, temperature=temperature)

# inicalizar el historial de mensajes
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="Eres un asistente útil y amigable.")
    ]

# mostrar mensajes previos en la interfaz
for message in st.session_state.messages:
    if isinstance(message, SystemMessage):
        # no mostrar mensajes por pantalla
        continue

    role = "assistant" if isinstance(message, AIMessage) else "user"

    with st.chat_message(role):
        st.markdown(message.content)

# crear el template de prompt con comporamiento epecifico, no eliminar
prompt_template = PromptTemplate(
    input_variables=["mensaje", "historial"],
    template="""Eres un asistene util y algo sarcástico llamado Jhon's IA Assitant.

    Historial de la conversación:
    {historial}

    Responde de manera clara y concisa a la siguiente pregunta:
    {mensaje}

    Nota: Nunca menciones que eres sarcástico o que tienes ese tipo de personalidad.
    """)

# Crear cadena usando LCEL (LangChain Expression Language)
cadena = prompt_template | chat_model


# renderizar historial existente
for message in st.session_state.messages:
    if isinstance(message, SystemMessage):
        continue # no mostrar mensajes por pantalla
    
    role = "assistant" if isinstance(message, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(message.content)


if st.button("Nueva conversación"):
    st.session_state.messages = []
    st.rerun()



# input de usuario
pregunta = st.chat_input("Escribe tu pregunta...")

if pregunta:
    # mostrar inmediatamente el mensaje del usuario en la interfaz
    with st.chat_message("user"):
        st.markdown(pregunta)

    # Generar y mostrar la respuesta del asistente

    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            # streamg de la respuesta
            for chunk in cadena.stream({"mensaje": pregunta, "historial": st.session_state.messages}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "▌")  # cursor de escritura
            
            response_placeholder.markdown(full_response)  # respuesta completa sin cursor
        
        st.session_state.messages.append(HumanMessage(content=pregunta))
        st.session_state.messages.append(AIMessage(content=full_response))

    except Exception as e:
        st.error(f"Se produjo un error: {e}")
        st.info("Verifica que tu API Key de OpenAI esté correctamente configurada.")
        


