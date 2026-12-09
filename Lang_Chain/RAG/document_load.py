from langchain_unstructured import UnstructuredLoader

loader = UnstructuredLoader(file_path= "kaveri-hospital-handbook.pdf",strategy="fast")


docs = loader.load()

print(len(docs))