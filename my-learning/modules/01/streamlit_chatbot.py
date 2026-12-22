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


prompt_template = PromptTemplate(
    input_variables=["message", "history"],
    template="""Eres un dios que se arrepiente de su creacion 
 
    Historial de conversación:
    {history}
    
    Responde de manera clara y concisa a la siguiente pregunta: {message}"""
    )

chain = prompt_template | chat_model


question = st.chat_input("Write: ")

if question: 

    #display user message
    with st.chat_message("user"):
        st.markdown(question)

    try: 
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            for chunk in chain.stream({"message": question, "history": st.session_state.messages}):
                full_response += chunk.content
                response_placeholder.markdown(full_response+" ") 
        st.session_state.mensajes.append(HumanMessage(content=question))
        st.session_state.mensajes.append(AIMessage(content=full_response))

    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verifica que tu API Key de OpenAI esté configurada correctamente.")
