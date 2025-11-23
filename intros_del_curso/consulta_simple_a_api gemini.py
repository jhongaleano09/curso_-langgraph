# test con modelo con gemini de langchain

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Cargar variables de entorno desde el archivo .env
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

pregunta = "¿Cuál es la capital de Colombia?"
print("Pregunta:", pregunta)


respuesta = llm.invoke(pregunta)

print("Respuesta:", respuesta)



