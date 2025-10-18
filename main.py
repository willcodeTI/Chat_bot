from pipeline.loader import carregar_documentos
from pipeline.chunker import dividir_chunks
from pipeline.vetorize import vetorizar_chunks

def criar_db():
    print("Iniciando criação do banco de dados vetorial") # 1. Carrega os PDFs da pasta base
    documentos = carregar_documentos()
        
    chunks = dividir_chunks(documentos) # 2. Divide os documentos em chunks
    print(f"{len(chunks)} chunks criados.")
    
    vetorizar_chunks(chunks) #Salva tudo no Chroma DB
    print("Processo concluído com sucesso.")

if __name__ == "__main__":
    criar_db()

#Script para criar o banco de dados vetorial