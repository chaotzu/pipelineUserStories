from ollama_client import ask_llm

def generate_tasks(stories):

   prompt = f"""
   Divide las historias en tareas técnicas.

   Historias:
   {stories}
   """

   return ask_llm(prompt)
