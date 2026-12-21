from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

llm = ChatOpenAI(model="gpt-6.1-terra")
question = "how much cost a trip from mexico city to buenos aires argentina first week of may?"
response = llm.invoke(question)

print(response.content)
