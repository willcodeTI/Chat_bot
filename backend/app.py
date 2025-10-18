from fastapi import FastAPI
from pydantic import BaseModel
from .retriever import gerar_resposta

app = FastAPI()
class PerguntaRequest(BaseModel):
    pergunta: str

@app.post("/pergunta")
def responder(request: PerguntaRequest):
    resposta = gerar_resposta(request.pergunta)
    return {"resposta":resposta}

@app.get("/health")
def health():
    return {"status": "ok"}

# FastAPI: endpoints para o frontend se comunicar com o backend
# /pergunta: recebe pergunta e retorna resposta
# /health: endpoint de teste, verifica se a API está rodando