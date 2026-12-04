import ollama
model_name = "llama3.2:latest"

massages = [
    {
        "role" : "system",
        "content" : "You are a helpful assistant.if conversation is finished, reply 'goodbye' and end the conversation."
    }
]

while True:
    user_prompt = input("you: ")
    if user_prompt.lower() == "goodbye":
        print("Assistant: Goodbye!")
        break
    user_role = {
        "role" : "user",
        "content" : user_prompt
    }
    massages.append(user_role)

    response = ollama.chat(model = model_name, messages = massages)

    print("Assistant:", response.message.content)

    assistant_role = {
        "role" : "assistant",
        "content" : response.message.content
    }

    massages.append(assistant_role)

