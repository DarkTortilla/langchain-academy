import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


#main page ocnfiguration

st.set_page_config(page_title="High and Dry")
st.title("Langchain chatbot")
st.markdown("write")

with st.sidebar:
    st.header("Configuración")
    effort = st.selectbox("Effort", ["low", "medium", "high",])
    model_name = st.selectbox("Model", ["gpt-6-luna", "gpt-6.1-terra", "gpt-6.1-sol"])

    chat_model = ChatOpenAI(model=model_name, reasoning_effort=effort)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    print(msg)
    if isinstance(msg, SystemMessage):
        continue

    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

question = st.chat_input("Write: ")

if question: 


    prompt_template = PromptTemplate(
    input_variables=["mensaje", "historial"],
    template="""Eres un dios que se arrepiente de su creacion 
 
    Historial de conversación:
    {history}
    
    Responde de manera clara y concisa a la siguiente pregunta: {message}"""
    )

    #display user message
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.messages.append(HumanMessage(content=question))
    response = chat_model.invoke(st.session_state.messages)

    with st.chat_message("assistant"):
        st.markdown(response.content)
    st.session_state.messages.append(AIMessage(content=response.content))
