from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

llm = ChatOllama(model = "llama3.2:latest")

parse = StrOutputParser()

question_prompt_template = ChatPromptTemplate.from_template("explain in 3 lines:\n  {question}")
rate_prompt_template = ChatPromptTemplate.from_template("question:{question}\n answer : {answer}\n"
"rate the answer in 1 to 5 and give feedback in one line")

out_put = question_prompt_template | llm | parse
print(out_put.invoke({"question" : "What is biology?"}))

feedback_chain = RunnablePassthrough.assign(answer = out_put) | rate_prompt_template | llm | parse
print(feedback_chain.invoke({"question" : "What is biology?"}))


