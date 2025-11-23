# test con modelo gpt-5-nano de langchain
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Cargar variables de entorno desde el archivo .env
load_dotenv()

llm = ChatOpenAI(model="gpt-5-nano", temperature=0.7)

pregunta = "¿Cuál es la capital de Francia?"
print("Pregunta:", pregunta)


respuesta = llm.invoke(pregunta)

print("Respuesta:", respuesta)

