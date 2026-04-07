import chromadb
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# SETUP
# ============================================================

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(path="./rag_db")

# Initialize Groq
llm_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============================================================
# STEP 1: Prepare knowledge base
# ============================================================

knowledge_base = [
    {
        "text": "Our company offers a 30-day money-back guarantee on all products. If you're not satisfied, you can return the item within 30 days for a full refund.",
        "metadata": {"source": "return_policy", "category": "policy"}
    },
    {
        "text": "Standard shipping takes 3-5 business days. Express shipping takes 1-2 business days. Free shipping on orders over $50.",
        "metadata": {"source": "shipping_policy", "category": "policy"}
    },
    {
        "text": "We accept Visa, Mastercard, American Express, PayPal, and Apple Pay. All payments are processed securely through Stripe.",
        "metadata": {"source": "payment_methods", "category": "policy"}
    },
    {
        "text": "Customer support is available Monday-Friday, 9 AM to 6 PM EST. You can reach us via email at support@company.com or call 1-800-123-4567.",
        "metadata": {"source": "support_hours", "category": "contact"}
    },
    {
        "text": "Our products are made from sustainable materials and are eco-friendly. We are committed to reducing our carbon footprint.",
        "metadata": {"source": "sustainability", "category": "about"}
    }
]

# ============================================================
# STEP 2: Create collection and add documents
# ============================================================

# Delete if exists
try:
    chroma_client.delete_collection("company_docs")
except:
    pass

collection = chroma_client.create_collection(
    name="company_docs",
    metadata={"description": "Company policy and information"}
)

# Add documents
collection.add(
    documents=[doc["text"] for doc in knowledge_base],
    metadatas=[doc["metadata"] for doc in knowledge_base],
    ids=[f"doc_{i}" for i in range(len(knowledge_base))]
)

print(f"✅ Added {len(knowledge_base)} documents to vector database\n")

# ============================================================
# STEP 3: RAG Function
# ============================================================

def rag_query(question: str, n_results: int = 3) -> str:
    """
    Complete RAG workflow:
    1. Retrieve relevant documents
    2. Augment prompt with context
    3. Generate answer using LLM
    """
    
    print(f"\n{'='*70}")
    print(f"Question: {question}")
    print(f"{'='*70}")
    
    # RETRIEVAL
    print("\n🔍 Retrieving relevant documents...")
    results = collection.query(
        query_texts=[question],
        n_results=n_results
    )
    
    retrieved_docs = results['documents'][0]
    distances = results['distances'][0]
    
    print(f"Found {len(retrieved_docs)} relevant documents:\n")
    for i, (doc, dist) in enumerate(zip(retrieved_docs, distances)):
        similarity = 1 - dist
        print(f"{i+1}. (Similarity: {similarity:.3f}) {doc[:80]}...")
    
    # AUGMENTATION
    context = "\n\n".join(retrieved_docs)
    
    prompt = f"""You are a helpful customer service assistant. Answer the user's question based ONLY on the context provided below. If the answer is not in the context, say "I don't have that information."

Context:
{context}

Question: {question}

Answer:"""
    
    # GENERATION
    print("\n🤖 Generating answer...")
    response = llm_client.chat.completions.create(
        model="llama2-70b-4096",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,  # Lower temperature for factual answers
        max_tokens=200
    )
    
    answer = response.choices[0].message.content
    
    print(f"\n💬 Answer: {answer}")
    print(f"\n{'='*70}\n")
    
    return answer

# ============================================================
# STEP 4: Test RAG system
# ============================================================

test_questions = [
    "What is your return policy?",
    "How long does shipping take?",
    "What payment methods do you accept?",
    "How can I contact customer support?",
    "Are your products eco-friendly?",
    "Do you sell laptops?"  # Not in knowledge base
]

for question in test_questions:
    rag_query(question, n_results=2)