import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key = os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages = [
        {
            "role" : "user", "content" : "Explain the concept of artificial intelligence in simple terms."
        }
    ],
    temperature=0.7,
    max_tokens=1024
)

print(f"\nQuestion: What is artificial intelligence?")
print(f"\nAnswer: {response.choices[0].message.content}")
print(f"\nTokens used: {response.usage.total_tokens}")
print(f"\nPrompt tokens: {response.usage.prompt_tokens}")
print(f"\nCompletion tokens: {response.usage.completion_tokens}")


conversation_history = [
    {
        "role": "user", "content": "explain me what is cryptocurrency"
    }
]

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=conversation_history,
    temperature=0.5,
    max_tokens=150
)

answers = response.choices[0].message.content
print(f"\nQuestion:{conversation_history[-1]['content']}")
print(f"\nAnswer:{answers}")

conversation_history.append({"role": "assistant", "content": answers})
conversation_history.append({"role": "user", "content": "Can you give me some examples?"})

response= client.chat.completions.create(
    model = os.getenv("MODEL"),
    messages = conversation_history,
    temperature = 0.7,
    max_tokens = 250
)

print(f"\nAnswers: {response.choices[0].message.content}")
print(f"\nTokens used: {response.usage.total_tokens}")
print(f"\nPrompt tokens: {response.usage.prompt_tokens}")
print(f"\nCompletion tokens: {response.usage.completion_tokens}")
print(f"\nConversation history: {conversation_history}")
