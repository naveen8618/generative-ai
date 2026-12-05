from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {subject} teacher. Reply in one line"),
    ("user", "{question}" )
])

prompt = prompt_template.invoke({
    "subject" : "math",
    "question" : "what is trigonometry?"
})



model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name )

response = llm.invoke(prompt)

parser = StrOutputParser()

response = parser.invoke(response)

print(response)


# from langchain_ollama import ChatOllama
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# prompt_template = ChatPromptTemplate.from_messages([
#     ("system", "You are a {subject} teacher. Reply in one line"),
#     ("user", "{question}" )
# ])

# model_name = "llama3.2:latest"

# llm = ChatOllama(model=model_name )

# parser = StrOutputParser()

# response = parser.invoke(llm.invoke(prompt_template.invoke({
#     "subject" : "math",
#     "question" : "what is trigonometry?"
# })))

# print(response)