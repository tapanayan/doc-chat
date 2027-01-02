import requests
embed_endpoint="http://localhost:8000/embed"

def perform_embedding(texts: list[str]):
    response = requests.post(embed_endpoint,json={"texts": texts})
    vectors = response.json()["embeddings"]
    return vectors