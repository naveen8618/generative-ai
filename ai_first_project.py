import ollama

messages = [
    {
        "role" : "system",
     "content" : "You are an farmer. Reply me in one line"
     },
     {
         "role" : "user",
         "content" : "what is ai?"
     }
]
model_name = "llama3.2:latest"

response = ollama.chat(model = model_name, messages = messages)

print(response.message.content)
