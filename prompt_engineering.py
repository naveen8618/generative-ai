import ollama

model_name = "llama3.2:latest"

#1. Role

'''What it is: Sets who the AI should act as in the "system" message—defining perspective, expertise, and tone.   Street food / cafe example:"You are a local food writer for a Bengaluru street food and cafe guide."'''

system_role_content = "You are a local food writer for a Bengaluru street food and cafe guide."

#2.Task

'''What it is: The core instruction—what you actually want the AI to do.   Street food / cafe example:"Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors.'''

user_role_content = "Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors."

#3. Constraints 

'''What it is: Boundaries that narrow down the output—such as word count, target audience, tone, exact number of items, and what to avoid.   Street food / cafe example:"Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors.150 words. Audience: travelers new to South Indian food. Warm, inviting tone. Exactly three dishes. No culinary jargon.'''

user_role_content_v1 = "Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors. 150 words. Audience: travelers new to South Indian food. Warm, inviting tone. Exactly three dishes. No culinary jargon."

#4. Format 

'''What it is: Controls the exact visual layout and structure of the response so it isn't just a wall of text.   Street food / cafe example:"...150 words, new travelers, warm and inviting, exactly three dishes, no jargon.Format: three bullets (dish name, key flavor, best time to eat), then a one-line closing tip.'''
user_role_content_v2 = "Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors. 150 words. Audience: travelers new to South Indian food. Warm, inviting tone. Exactly three dishes. No culinary jargon. Format: three bullets (dish name, key flavor, best time to eat), then a one-line closing tip."

#5. Examples

'''What it is: Adds a sample output inside the prompt so the AI copies the exact rhythm and style you want.   Street food / cafe example:"...Format: three bullets, then a closing line.Example bullet: Masala Dosa: Crisp golden crepe filled with spiced potato mash. Best in the morning.'''

user_role_content_v3 = "Write an introduction to Bengaluru's iconic breakfast spots for first-time visitors. 150 words. Audience: travelers new to South Indian food. Warm, inviting tone. Exactly three dishes. No culinary jargon. Format: three bullets (dish name, key flavor, best time to eat), then a one-line closing tip. Example bullet: Masala Dosa: Crisp golden crepe filled with spiced potato mash. Best in the morning."

#1. Zero-Shot Prompting 

'''What it is: Asking the model to do a task directly with zero examples of the desired output.   When it works best: Simple, well-defined tasks where standard formatting is already clear.Street food / cafe example:"Write a one-line bullet about Bengaluru filter coffee for a food guide, including the best time of day to drink it.'''

user_role_content_v4 = "Write a one-line bullet about Bengaluru filter coffee for a food guide, including the best time of day to drink it."

#2. Few-Shot Prompting 

'''What it is: Giving multiple examples (2+) showing the exact pattern, tone, and structure before asking the model to complete the next item.   Why it helps: Strongly locks in style, length, and formatting without writing long rules.Street food / cafe example:Write bullets in this style, then do Filter Coffee:Masala Dosa: Crisp rice crepe stuffed with spiced potato mash. Best in the morning.Benne Dosa: Buttery golden dosa served with coconut chutney. Best for breakfast.Filter Coffee:'''

user_role_content_v5 = "Write bullets in this style, then do Filter Coffee: Masala Dosa: Crisp rice crepe stuffed with spiced potato mash. Best in the morning. Benne Dosa: Buttery golden dosa served with coconut chutney. Best for breakfast. Filter Coffee:"

#3. Think-First Prompting 

'''What it is: Instructing the model to reason through key factors first (like time, constraints, or trade-offs) before giving its recommendation.   Why it helps: Reduces rushed or impractical answers when multiple conditions matter.Street food / cafe example:"I have 2 hours on a rainy Sunday evening in Indiranagar and want hot snacks and chai. Think through crowd levels and travel time first, then recommend two spots.'''

user_role_content_v6 = "I have 2 hours on a rainy Sunday evening in Indiranagar and want hot snacks and chai. Think through crowd levels and travel time first, then recommend two spots."


messages = [
    {
        "role" : "system",
        "content" : system_role_content
     },
     {
         "role" : "user",
         "content" : user_role_content_v6
     }
]


response = ollama.chat(model = model_name, messages = messages)

print(response.message.content)