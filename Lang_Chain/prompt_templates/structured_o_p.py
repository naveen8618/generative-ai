from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

llm = ChatOllama(model="llama3.2:latest")

class UserDetails(BaseModel):
    name : str = Field(description="user name")
    age : int = Field(description="user age")
    mail : str = Field(description="user mail id")


str_op = llm.with_structured_output(UserDetails)

text = "Hii, i'm naveen i'm 22 years old and my mail id is naveen@gmail.com"

responce = str_op.invoke(f"Extract user name, age, email from the text: {text}")

print(responce)

