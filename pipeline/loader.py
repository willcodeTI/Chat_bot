from config import PASTA_BASE
from langchain_community.document_loaders import PyPDFDirectoryLoader


def carregar_documentos(): #
    carregador = PyPDFDirectoryLoader(PASTA_BASE, glob="*.pdf")
    documentos = carregador.load()
    return documentos

# Funções para carregar arquivos PDF/DOCX/TXT
# Exemplo: PyPDFDirectoryLoader para pegar todos os PDFs da pasta base