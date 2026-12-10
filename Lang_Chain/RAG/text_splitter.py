# from langchain_text_splitters import RecursiveCharacterTextSplitter

# text = '''Artificial Intelligence (AI) enables machines to learn, reason, and solve problems. It powers intelligent applications through machine learning,
# deep learning, natural language processing, and generative AI, transforming how we work and live.'''

# splitter = RecursiveCharacterTextSplitter(chunk_size=25, chunk_overlap=15)

# chunks = splitter.split_text(text)

# print(chunks)

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_unstructured import UnstructuredLoader 

loader = UnstructuredLoader(file_path="kaveri-hospital-handbook.pdf")

docs = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=25, chunk_overlap=15)

chunks = splitter.split_documents(docs)

print(len(chunks))
print(chunks[0:5])