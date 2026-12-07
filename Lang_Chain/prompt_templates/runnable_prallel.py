from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

aretical = "Tumakuru, Karnataka, lies 70 km from Bangalore and is known as the “Coconut City.” Renamed in 2014, it serves as the district headquarters with a population exceeding 26 lakh. ⁠ The city blends industrial growth with rich heritage, featuring ancient temples like Siddaganga Math and natural attractions such as Devarayanadurga hills."

llm = ChatOllama(model = "llama3.2:latest")

parse = StrOutputParser()

#LCEL langchaoin expression language
chain_1 = ChatPromptTemplate.from_template("explain in 2 lines:\n  {texr}") | llm | parse
chain_2 = ChatPromptTemplate.from_template("give 3 hash tags:\n  {texr}") | llm | parse
chain_3 = ChatPromptTemplate.from_template("give 3 quiz question:\n  {texr}") | llm | parse

parallel = RunnableParallel(explanation = chain_1, hash_tags = chain_2, quiz_question = chain_3) 

result = parallel.invoke({"texr" : aretical})

# print(result)
for key, value in result.items():
    print(f"{key}:\n {value}")