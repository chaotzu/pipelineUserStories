from ollama_client import ask_llm

def generate_stories(requirements):

   prompt = f"""
   Convierte estos requerimientos
   en historias Scrum.

   Requerimientos:
   {requirements}
   """

   return ask_llm(prompt)
