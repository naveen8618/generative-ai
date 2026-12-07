from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import List

llm = ChatOllama(model="llama3.2:latest")

class Book(BaseModel):
    name : str = Field(description="book name")
    author : str = Field(description="book's author")
    year : int = Field(description="published year")


class BookCollection(BaseModel):
    books : List[Book] = Field(description="list of books")


str_op = llm.with_structured_output(BookCollection)

response = str_op.invoke("suggest 3 best comick books")

print(response.books)

