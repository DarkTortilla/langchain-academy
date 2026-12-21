from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
# Use LangChain Expression Language for the chain

llm = ChatOpenAI(model="gpt-6-luna")

#Templates example
template = PromptTemplate(
    input_variables=["name"],
    template="Greet the user named: {name}"
)

#Chain
#chain = LLMChain(llm=llm, promt = template)
chain = template | llm

result = chain.invoke({"name":"Finux"})
#result = chain.run()
print(result.content)