import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(prompt,system_message="none"):
    massage=[]
    if system_message:
        massage.append({"role":"system","content":system_message})
        massage.append({"role":"user","content":prompt})
    else:
        massage.append({"role":"user","content":prompt})
    response=client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages=massage,
        temperature=0.7,
        max_tokens=1000
    )
    return response.choices[0].message.content

# ============================================================
# TECHNIQUE 1: Zero-Shot Prompting
# ============================================================
print("="*70)
print("TECHNIQUE 1: ZERO-SHOT (No Examples)")
print("="*70)

prompt = """Classify the sentiment of this review:
'The food was okay but the service was terrible.'"""

result = ask_llm(prompt)
print(f"\nPrompt: {prompt}")
print(f"\nResult: {result}")

# ============================================================
# TECHNIQUE 2: Few-Shot Prompting (With Examples)
# ============================================================
print("\n" + "="*70)
print("TECHNIQUE 2: FEW-SHOT (With Examples)")
print("="*70)

prompt = """Classify the sentiment as Positive, Negative, or Neutral.

Examples:
Review: "Amazing food, great service!"
Sentiment: Positive

Review: "Terrible experience, would not recommend."
Sentiment: Negative

Review: "It was fine, nothing special."
Sentiment: Neutral

Now classify:
Review: "The food was okay but the service was terrible."
Sentiment:"""

result = ask_llm(prompt)
print(f"\nWith examples (few-shot):")
print(f"Result: {result}")

# ============================================================
# TECHNIQUE 3: Chain-of-Thought (Step-by-Step Reasoning)
# ============================================================
print("\n" + "="*70)
print("TECHNIQUE 3: CHAIN-OF-THOUGHT (Reasoning)")
print("="*70)

prompt = """Question: A store has 15 apples. They sell 8 and receive a shipment of 12. How many do they have?

Let's think step by step:"""

result = ask_llm(prompt)
print(f"\nPrompt: {prompt}")
print(f"\nReasoning: {result}")

# ============================================================
# TECHNIQUE 4: Role Prompting
# ============================================================
print("\n" + "="*70)
print("TECHNIQUE 4: ROLE PROMPTING (Persona)")
print("="*70)

system_msg = "You are a senior Python developer with 10 years of experience."
prompt = "Explain list comprehensions to a beginner."

result = ask_llm(prompt, system_msg)
print(f"\nSystem: {system_msg}")
print(f"Prompt: {prompt}")
print(f"\nResult: {result}")

# ============================================================
# TECHNIQUE 5: Structured Output
# ============================================================
print("\n" + "="*70)
print("TECHNIQUE 5: STRUCTURED OUTPUT (JSON)")
print("="*70)

prompt = """Extract information from this text and return as JSON:

"John Smith, age 32, works as a Software Engineer at Google in California."

Return format:
{
  "name": "",
  "age": ,
  "occupation": "",
  "company": "",
  "location": ""
}"""

result = ask_llm(prompt)
print(f"\nResult:\n{result}")

print("\n" + "="*70)
print("✅ PROMPT ENGINEERING PRINCIPLES")
print("="*70)
print("""
1. Be specific and clear
2. Provide examples (few-shot)
3. Ask for step-by-step reasoning (CoT)
4. Use system messages for persona/instructions
5. Request structured outputs (JSON, bullet points)
6. Lower temperature (0.1-0.3) for factual tasks
7. Higher temperature (0.7-1.0) for creative tasks
""")