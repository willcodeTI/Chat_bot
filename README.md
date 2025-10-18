# Chatbot com RAG (Retrieval-Augmented Generation) e Streamlit

## Descrição
Este projeto é um chatbot de conversação que permite ao usuário enviar arquivos PDF e fazer perguntas com respostas fundamentadas nos documentos enviados. Utiliza **FastAPI** para o backend, **Streamlit** para a interface web e **LangChain** para o pipeline de RAG com embeddings.

---

## Funcionalidades

- Upload de múltiplos arquivos PDF.
- Extração de texto e divisão em **chunks** configuráveis.
- Vetorização dos chunks utilizando **OpenAI Embeddings**.
- Armazenamento em banco vetorial (**Chroma**).
- Busca de trechos relevantes e geração de respostas via RAG.
- Interface amigável com **Streamlit**.
- Endpoint `/health` para verificar se a API está rodando.
- Configuração de parâmetros como `k`, tamanho do chunk e temperatura.

---

## Tecnologias e Frameworks

- **Python 3.13+**
- **FastAPI** – Backend REST API.
- **Streamlit** – Interface web.
- **LangChain** – Pipeline RAG e vetorização.
- **Chroma** – Banco vetorial.
- **OpenAI** – Modelo de linguagem para geração de respostas.
- **python-dotenv** – Carregamento de variáveis de ambiente.

---

## Estrutura do Projeto

chat_bot/
│
├─ backend/
│ ├─ app.py # FastAPI endpoints
│ ├─ retriever.py # Função de RAG e geração de respostas
│ └─ init.py
│
│
├─ base/ # Pasta para armazenar PDFs
│
├─ db/ # Banco vetorial
│
├─ frontend/
│ └─ app.py # Interface Streamlit
│
├─ pipeline/
│ ├─ loader.py # Carrega PDFs e extrai texto
│ ├─ chunker.py # Divide texto em chunks
│ ├─ vetorize.py # Gera embeddings e salva no DB
│ └─ init.py
│
├─ .env # Variáveis de ambiente (não versionado)
├─ config.py #  Carrega variáveis do .env
├─ main.py # cria banco de dados vetorial
├─ requirements.txt
└─ README.md

---

## Configuração do ambiente

1. Clone o projeto:

```bash
git clone https://github.com/willcodeTI/Chat_bot.git
cd Chat_bot


Crie e ative um ambiente virtual:
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

dependencias: 
pip install -r requirements.txt

Configure o arquivo .env com sua chave da OpenAI:
OPENAI_API_KEY=your_openai_api_key

Como rodar backend:
uvicorn backend.app:app --reload
Frontend (Streamlit):
streamlit run frontend/app.py

Observações:

PDFs enviados devem estar na pasta base/ ou via upload na interface.

O parâmetro k no retriever controla quantos chunks mais relevantes são usados para gerar a resposta.