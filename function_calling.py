import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============================================================
# STEP 1: Define your tools/functions
# ============================================================

def get_weather(city: str) -> dict:
    """Simulated weather API (in real app, call actual API)"""
    # This is fake data - in reality you'd call OpenWeatherMap API
    fake_weather = {
        "Delhi": {"temp": 28, "condition": "Sunny"},
        "Mumbai": {"temp": 32, "condition": "Humid"},
        "Bangalore": {"temp": 24, "condition": "Pleasant"}
    }
    return fake_weather.get(city, {"temp": 25, "condition": "Unknown"})

def calculate(expression: str) -> float:
    """Calculator function"""
    try:
        # WARNING: eval() is dangerous in production! Use a safe math parser
        result = eval(expression)
        return result
    except:
        return "Error: Invalid expression"

# ============================================================
# STEP 2: Define tool schemas (tell LLM about your functions)
# ============================================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name, e.g., Delhi, Mumbai"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Perform mathematical calculations",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Math expression like '157 * 234'"
                    }
                },
                "required": ["expression"]
            }
        }
    }
]

# ============================================================
# STEP 3: Function calling flow
# ============================================================

def chat_with_tools(user_message: str):
    """Complete function calling workflow"""
    
    messages = [{"role": "user", "content": user_message}]
    
    print(f"\n{'='*70}")
    print(f"User: {user_message}")
    print(f"{'='*70}")
    
    # First API call - LLM decides if it needs tools
    response = client.chat.completions.create(
        model="llama3-70b-8192",  # Use llama3 for better function calling
        messages=messages,
        tools=tools,
        tool_choice="auto",  # Let LLM decide
        temperature=0.1  # Lower for more accurate tool use
    )
    
    response_message = response.choices[0].message
    
    # Check if LLM wants to call a function
    if response_message.tool_calls:
        print("\n🔧 LLM wants to use tools!\n")
        
        # Add LLM's response to conversation
        messages.append(response_message)
        
        # Execute each tool call
        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments) #json.loads() = Load String (JSON string → Python dict)
            
            print(f"Tool: {function_name}")
            print(f"Arguments: {function_args}")
            
            # Call the actual function
            if function_name == "get_weather":
                function_response = get_weather(**function_args)
            elif function_name == "calculate":
                function_response = calculate(**function_args)
            else:
                function_response = {"error": "Unknown function"}
            
            print(f"Result: {function_response}\n")
            
            # Add function result to conversation
            messages.append({
                "tool_call_id": tool_call.id,
                "role": "tool",
                "name": function_name,
                "content": json.dumps(function_response)
            })
        
        # Second API call - LLM uses function results to answer
        final_response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=messages
        )
        
        final_answer = final_response.choices[0].message.content
        print(f"🤖 Final Answer: {final_answer}")
        
    else:
        # No tools needed, direct answer
        print(f"\n💬 Direct Answer: {response_message.content}")

# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    # Test 1: Weather query (needs tool)
    chat_with_tools("What's the weather in Delhi?")
    
    # Test 2: Math query (needs tool)
    chat_with_tools("What is 157 multiplied by 234?")
    
    # Test 3: General query (no tool needed)
    chat_with_tools("What is artificial intelligence?")