from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# model = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=1.4)

# result = model.invoke("What is the capital of pakistan?")

# print(result.content)


for temp in [0.0, 0.3, 0.7, 1.0]:
    print(f"\n--- Temperature: {temp} ---")
    model = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=temp)
    
    response = model.invoke("Explain quantum computing in simple terms.")
    print(response.content)
