from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


docs = [
    "Artificial Intelligence enables machines to perform intelligent tasks.",
    "Machine Learning allows computers to learn patterns from data.",
    "Deep Learning uses neural networks to process complex information.",
    "Natural Language Processing helps computers understand human language.",
    "Generative AI creates new content such as text, images, and code."
]

embedding_model = OllamaEmbeddings(model="embeddinggemma-2:latest")

vector_store = Chroma.from_texts(embedding = embedding_model,
                                texts = docs,
                                persist_directory="./embedding")

similarity = vector_store.similarity_search("artificial integigence")

print(similarity[0].page_content)
