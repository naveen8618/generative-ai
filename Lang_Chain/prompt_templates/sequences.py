from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {subject} teacher. Reply in one line"),
    ("user", "{question}" )
])

llm = ChatOllama(model = "llama3.2:latest")
parser = StrOutputParser()
chain = prompt_template | llm | parser

# response = chain.invoke({
#     "subject" : "math",
#     "question" : "what is trigonometry?"
# })

# print(response)


for ch in chain.stream({
    "subject" : "math",
    "question" : "what is trigonometry?"
}):
    print(ch, end="", flush=True)

