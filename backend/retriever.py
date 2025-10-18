from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
import random

load_dotenv()

CAMINHO_DB = 'db'

prompt_template = '''
Responda de forma amigável e simpática, como se estivesse conversando com uma pessoa:
{pergunta}

com base nessas informações:

{base_conhecimento}'''
saudacoes = ["oi", "olá", "ola", "tudo bem?", "oi, tudo bem?"]
respostas_legais = ["Opa colega! qual sua duvida de hoje?", "Como você está? me fale qual sua duvida", "Olá! Tudo bem por aí? oque você deseja?", "Oi! Que bom te ver aqui! qual sua duvida?", "ooopa, oque deseja?"]

def gerar_resposta(pergunta: str, k: int = 3, relevancia_min: float = 0.7)-> str:

    if pergunta.lower() in saudacoes:
        return random.choice(respostas_legais)
    
    #carregar banco de dados
    funcao_embedding = OpenAIEmbeddings()

    db = Chroma(persist_directory=CAMINHO_DB, embedding_function=funcao_embedding)

    #comparar perguntar do usuario (embenddin) com o meu banco de dados
    resultados = db.similarity_search_with_relevance_scores(pergunta, k=k)
    if len(resultados) == 0 or resultados[0][1] < relevancia_min:
        return "não achei uma informação relevante na base"
        
    
    textos_resultados = [doc.page_content for doc, score in resultados]
    base_conhecimento = "\n\n----\n\n".join(textos_resultados)

    prompt = ChatPromptTemplate.from_template(prompt_template)
    llm = ChatOpenAI(temperature=0)
    respostas = (prompt| llm).invoke({"pergunta": pergunta, "base_conhecimento": base_conhecimento})
    return respostas.content

# Lógica de RAG (retrieval + geração de resposta)
# 1. Recebe pergunta do usuário
# 2. Busca chunks mais relevantes no Chroma DB
# 3. Cria prompt com base nos chunks recuperados
# 4. Envia prompt para o LLM (ChatOpenAI) e retorna a resposta