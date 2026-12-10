from langchain_ollama import OllamaEmbeddings


docs = [
    "Artificial Intelligence enables machines to perform intelligent tasks.",
    "Machine Learning allows computers to learn patterns from data.",
    "Deep Learning uses neural networks to process complex information.",
    "Natural Language Processing helps computers understand human language.",
    "Generative AI creates new content such as text, images, and code."
]

embedding_model = OllamaEmbeddings(model="embeddinggemma-2:latest")

vector_embeddings = embedding_model.embed_documents(docs)

print(vector_embeddings)