import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class SimpleChatbot:
    def __init__(self, system_message=None):
        self.conversation_history = []
        
        if system_message:
            self.conversation_history.append({
                "role": "system",
                "content": system_message
            })
    
    def chat(self, user_message):
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get response
        response = client.chat.completions.create(
            model="llama2-70b-4096",
            messages=self.conversation_history,
            temperature=0.7,
            max_tokens=300
        )
        
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def get_history(self):
        return self.conversation_history
    
    def clear_history(self, keep_system=True):
        if keep_system and self.conversation_history and \
           self.conversation_history[0]["role"] == "system":
            self.conversation_history = [self.conversation_history[0]]
        else:
            self.conversation_history = []

# Demo
if __name__ == "__main__":
    print("="*70)
    print("SIMPLE CHATBOT DEMO")
    print("="*70)
    
    # Create chatbot with personality
    bot = SimpleChatbot(
        system_message="You are a helpful AI assistant specialized in explaining AI concepts clearly."
    )
    
    # Conversation
    print("\n🤖 Chatbot: Hello! I can help explain AI concepts. What would you like to know?")
    
    # Simulate conversation
    questions = [
        "What is machine learning?",
        "Can you give me an example?",
        "How is it different from traditional programming?"
    ]
    
    for question in questions:
        print(f"\n👤 You: {question}")
        response = bot.chat(question)
        print(f"\n🤖 Chatbot: {response}")
    
    print("\n" + "="*70)
    print("CONVERSATION HISTORY:")
    print("="*70)
    for i, msg in enumerate(bot.get_history()):
        print(f"\n{i}. {msg['role'].upper()}: {msg['content'][:100]}...")