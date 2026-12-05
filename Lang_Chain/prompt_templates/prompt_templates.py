from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {subject} teacher. Reply in one line"),
    ("user", "{question}" )
])

prompt = prompt_template.invoke({
    "subject" : "math",
    "question" : "what is trigonometry?"
})

print(prompt)

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name )

response = llm.invoke(prompt)

print(response.content)