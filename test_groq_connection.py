from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=100
)

response = llm.invoke("Say hello in one short sentence.")
print(response)