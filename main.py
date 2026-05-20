import json

from whisper_transcriber import transcribe

from agents.extractor import extract_requirements
from agents.stories import generate_stories
from agents.criteria import generate_criteria
from agents.tasks import generate_tasks

audio_path = "audio/reunion.mp3"

print("Transcribiendo audio...")
meeting_text = transcribe(audio_path)

print("Extrayendo requerimientos...")
requirements = extract_requirements(meeting_text)

print("Generando historias...")
stories = generate_stories(requirements)

print("Generando criterios...")
criteria = generate_criteria(stories)

print("Generando tareas...")
tasks = generate_tasks(stories)

output = {
   "meeting_text": meeting_text,
   "requirements": requirements,
   "stories": stories,
   "criteria": criteria,
   "tasks": tasks
}

with open("outputs/output2.json", "w", encoding="utf-8") as f:
   json.dump(output, f, indent=4, ensure_ascii=False)

print("Pipeline completado.")
