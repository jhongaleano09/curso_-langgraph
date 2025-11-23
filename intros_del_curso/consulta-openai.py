# usar gpt-5-nano siempre con openai, no cambiar modelo

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Cargar variables de entorno desde el archivo .env
load_dotenv()

chat = ChatOpenAI(model="gpt-5-nano", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre del usuario: {nombre}.\nAsistente:"
)


# Usar el método moderno sin LLMChain deprecado
resultado = (plantilla | chat).invoke({"nombre": "Jhon"})
print(resultado.content)



# se hizo uso del mecanismo de encadenamiento de prompt y chat
# iniciamos uso de langchain de forma moderna
# langchain expression language (lCEL)
