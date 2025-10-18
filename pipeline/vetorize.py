from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from config import DB_DIR
import os

def vetorizar_chunks(chunks,):
    embeddings = OpenAIEmbeddings()
    if os.path.exists(DB_DIR):
        print("Carregando banco de dados existente...")
        db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
        db.add_documents(chunks)
        print("Novos documentos adicionados ao banco.")
    else:
        print("Criando novo banco de dados...")
        db = Chroma.from_documents(chunks, embeddings, persist_directory=DB_DIR)
        print("Banco de dados criado com sucesso.")
    
    return db

# Funções para gerar embeddings (OpenAIEmbeddings)
# Salvar ou atualizar o banco vetorial Chroma