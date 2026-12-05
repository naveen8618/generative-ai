from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

messages = [
    SystemMessage(content="You are a funny assistant.Reply in one line"),
    HumanMessage(content="What is AI?")
]

model_name = "llama3.2:latest"

tempareture = [0,0.5,1,1.5]

for temp in tempareture:
    llm = ChatOllama(model=model_name )

    response = llm.invoke(messages)
    print(f"Temperature {temp}: {response.content}")