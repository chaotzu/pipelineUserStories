from ollama_client import ask_llm

def generate_criteria(stories):

   prompt = f"""
   Genera criterios de aceptación Gherkin.

   Historias:
   {stories}
   """

   return ask_llm(prompt)
