import os
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

# Agora você pode acessá-las com os.getenv()
PASTA_BASE = os.getenv("PASTA_BASE", "base") # Pasta com os PDFs que serão carregados
DB_DIR = os.getenv("DB_DIR", "db") # Pasta onde o Chroma vai armazenar o banco vetorial
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")