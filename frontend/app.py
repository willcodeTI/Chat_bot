import streamlit as st
import requests

st.title("GPLOTNI seu assistente")

API_URL = "http://127.0.0.1:8000/pergunta"


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Digite sua pergunta"):

    st.session_state.messages.append({"role": "user", "content": prompt})

    
    
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.spinner("Trabalhando na resposta..."):
            response = requests.post(API_URL, json={"pergunta": prompt})
            response.raise_for_status()
            resposta = response.json().get("resposta", "Não achei a informação na base.")
    except Exception as e:
        resposta = f"erro ao conectar ao servidor: {e}"

    st.session_state.messages.append({"role": "assistant", "content": resposta})

    with st.chat_message("assistant"):
        st.markdown(resposta)
    
# Interface do usuário com Streamlit
# 1. Caixa de chat para digitar perguntas
# 2. Mostra histórico de perguntas e respostas
# 3. Chama a API FastAPI para obter respostas do chatbot