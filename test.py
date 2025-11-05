from dotenv import load_dotenv
import os
import google.genai as genai

load_dotenv()  # ✅ loads .env file
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

for m in client.models.list():
    print(m.name)
