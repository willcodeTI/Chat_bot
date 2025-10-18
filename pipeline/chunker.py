from langchain.text_splitter import RecursiveCharacterTextSplitter


def dividir_chunks(documentos):
    separador_documentos = RecursiveCharacterTextSplitter(
        chunk_size=1000, # Tamanho dos chunks
        chunk_overlap=200, # Sobreposição entre chunks
        length_function=len,
        add_start_index=True,)
    chunks = separador_documentos.split_documents(documentos)
    print(len(chunks))
    return chunks

# Funções para dividir textos em chunks
# Configura chunk_size e chunk_overlap
# Retorna lista de chunks pronta para vetorização