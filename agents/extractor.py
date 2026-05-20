from ollama_client import ask_llm

def extract_requirements(meeting_text):

   prompt = f"""
   Extrae requerimientos funcionales.

   Devuelve una lista simple.

   Texto:
   {meeting_text}
   """

   return ask_llm(prompt)
