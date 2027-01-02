import requests
from pathlib import Path
from chunker import chunk_text
from domain.models import Chunk
from dboperations import saveEmbeddings

document_source_root='/Users/tapanayan/Documents/codebase/docs-source'
embed_endpoint="http://localhost:8000/embed"

def embed(chunks: list[Chunk],filename: str):
    texts=[]
    for chunk in chunks:
        texts.append(chunk.text)
    response = requests.post(embed_endpoint,
    json={"texts": texts})
    vectors = response.json()["embeddings"]
    print('Filename:',filename,' Embedding done.')
    saveEmbeddings(chunks=chunks,embeddings= vectors,filename=filename)

def start_injestion():
    folder = Path(document_source_root)
    md_files = list(folder.rglob("*.md"))
    for source_file in md_files:
        
        text_chunks = chunk_text(source_file.read_text(),source_file.absolute(),600,60)
        print('File name:',source_file.absolute(),' #chunks:',len(text_chunks))
        embed(text_chunks,source_file.absolute())

start_injestion()
