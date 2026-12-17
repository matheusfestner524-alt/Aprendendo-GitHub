from dotenv import load_dotenv
from google import genai

prompt = input("Prompt: ")
load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

with open("resultado.txt", "w", encoding="utf-8") as f:
    f.write(response.text or "")

print("Salvo em resultado.txt!")
print(response.text)