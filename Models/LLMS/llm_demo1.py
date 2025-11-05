from langchain_openai import OpenAI
from dotenv import load_dotenv
import os

# ✅ Load environment variables first
load_dotenv(dotenv_path=r"D:\Gen Ai\LangChain\.env")



llm = OpenAI(model='gpt-3.5-turbo-instruct')

result = llm.invoke("What is the capital of Pakistan?")
print(result)
