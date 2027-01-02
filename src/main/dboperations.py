import chromadb
from domain.models import Chunk

client = chromadb.HttpClient(host="localhost", port=8001)
docchat_collection=client.get_or_create_collection(name="docchat")

def saveEmbeddings(chunks: list[Chunk],embeddings: list[list[float]],filename: str):
    documents=[]
    metadatas=[]
    ids=[]
    for chunk in chunks:
        documents.append(chunk.text)
        metadata_instance = [("source",str(chunk.source)),("index",str(chunk.index))]
        metadatas.append(dict(metadata_instance))
        ids.append(str(chunk.index))
    docchat_collection.add(ids=ids,embeddings=embeddings,metadatas=metadatas,documents=documents)
    print('Filename:',filename,' db save done')

def executeQuery(query_text: str,query_vector: list,max_results: int=5):
    print('Executing query:',query_text)
    results = docchat_collection.query(
    query_embeddings=query_vector,
    n_results=max_results,  # Number of top matches to return
    include=["documents", "metadatas", "distances"]  # What data to return
    )
    print(results)