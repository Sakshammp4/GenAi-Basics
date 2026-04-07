import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============================================================
# PATTERN 1: Explicit JSON in prompt
# ============================================================

def extract_info_explicit(text: str) -> dict:
    """Extract structured info using prompt engineering"""
    
    prompt = f"""Extract information from this text and return ONLY valid JSON with no other text:

Text: {text}

Return this exact format:
{{
  "name": "full name",
  "age": number,
  "occupation": "job title",
  "company": "company name or null",
  "location": "city/country"
}}"""
    
    response = client.chat.completions.create(
        model="mixtral-8x7b-32768",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1  # Low temp for consistent structure
    )
    
    result_text = response.choices[0].message.content
    
    # Parse JSON (may need cleaning)
    try:
        # Try direct parse
        data = json.loads(result_text)
    except:
        # Sometimes LLM adds markdown - clean it
        cleaned = result_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]  # Remove ```json
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]  # Remove ```
        data = json.loads(cleaned.strip())
    
    return data

# ============================================================
# PATTERN 2: Pydantic-style schema (more robust)
# ============================================================

def extract_info_schema(text: str) -> dict:
    """Extract using detailed schema"""
    
    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "age": {"type": "integer"},
            "occupation": {"type": "string"},
            "company": {"type": ["string", "null"]},
            "location": {"type": "string"},
            "skills": {
                "type": "array",
                "items": {"type": "string"}
            }
        },
        "required": ["name", "age", "occupation"]
    }
    
    prompt = f"""Extract information from the text below.
Return a JSON object matching this schema:
{json.dumps(schema, indent=2)}

Text: {text}

JSON output:"""
    
    response = client.chat.completions.create(
        model="mixtral-8x7b-32768",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )
    
    result_text = response.choices[0].message.content.strip()
    
    # Clean and parse
    if result_text.startswith("```"):
        lines = result_text.split("\n")
        result_text = "\n".join(lines[1:-1])  # Remove first and last line
    
    return json.loads(result_text)

# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    test_text = """
    Sarah Johnson is a 28-year-old Senior Data Scientist working at Google 
    in Mountain View, California. She specializes in machine learning, 
    Python programming, and natural language processing.
    """
    
    print("="*70)
    print("TEST: Explicit JSON Prompting")
    print("="*70)
    
    result1 = extract_info_explicit(test_text)
    print(json.dumps(result1, indent=2))
    
    print("\n" + "="*70)
    print("TEST: Schema-based Extraction")
    print("="*70)
    
    result2 = extract_info_schema(test_text)
    print(json.dumps(result2, indent=2))