# test con modelo de OpenRouter usando LangChain
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Obtener la API key desde variables de entorno
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError(
        "❌ OPENROUTER_API_KEY no está configurada en el archivo .env\n"
        "Por favor, agrega la siguiente línea a tu archivo .env:\n"
        "OPENROUTER_API_KEY=tu_clave_api_openrouter"
    )

# Configurar OpenRouter con LangChain
# Esta es la forma correcta usando ChatOpenAI con base_url personalizado
llm = ChatOpenAI(
    model="x-ai/grok-4.1-fast:free",  # Puedes cambiar a otros modelos disponibles
    temperature=0.7,
    openai_api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

pregunta = "¿Cuál es la capital de Egipto?"
print("Pregunta:", pregunta)

respuesta = llm.invoke(pregunta)

print("Respuesta:", respuesta)

