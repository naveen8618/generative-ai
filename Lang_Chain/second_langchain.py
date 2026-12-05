from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

messages = [
    SystemMessage(content="You are a funny assistant.Reply in one line"),
    HumanMessage(content="What is AI?")
]

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name )

response = llm.invoke(messages)

print(response.content)