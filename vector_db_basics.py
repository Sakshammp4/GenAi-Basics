import chromadb
from chromadb.config import Settings

# ============================================================
# SETUP: Create ChromaDB client
# ============================================================

# Option 1: In-memory (data disappears when script ends)
client = chromadb.Client()

# Option 2: Persistent (data saved to disk)
# client = chromadb.PersistentClient(path="./chroma_db")

print("ChromaDB client created!\n")

# ============================================================
# STEP 1: Create a collection (like a table in SQL)
# ============================================================

# Delete if exists (for clean testing)
try:
    client.delete_collection("my_documents")
except:
    pass

# Create collection
collection = client.create_collection(
    name="my_documents",
    metadata={"description": "My first vector database"}
)

print(f"Collection created: {collection.name}\n")

# ============================================================
# STEP 2: Add documents
# ============================================================

documents = [
    "Python is a programming language used for AI and web development",
    "JavaScript is used for web development and frontend applications",
    "Machine learning is a subset of artificial intelligence",
    "Deep learning uses neural networks with multiple layers",
    "Natural language processing helps computers understand human language"
]

# Add to collection
# ChromaDB automatically creates embeddings!
collection.add(
    documents=documents,
    ids=[f"doc_{i}" for i in range(len(documents))],  # Unique IDs
    metadatas=[{"source": "tutorial", "index": i} for i in range(len(documents))]
)

print(f"Added {len(documents)} documents to collection\n")

# ============================================================
# STEP 3: Query (semantic search)
# ============================================================

query_text = "What is AI?"

results = collection.query(
    query_texts=[query_text],
    n_results=3  # Return top 3 most similar documents
)

print("=" * 70)
print(f"QUERY: {query_text}")
print("=" * 70)

for i, (doc, distance, metadata) in enumerate(zip(
    results['documents'][0],
    results['distances'][0],
    results['metadatas'][0]
)):
    print(f"\n{i+1}. Similarity: {1 - distance:.3f}")  # Convert distance to similarity
    print(f"   Document: {doc}")
    print(f"   Metadata: {metadata}")

# ============================================================
# STEP 4: Understanding distances/similarity
# ============================================================

print("\n" + "=" * 70)
print("UNDERSTANDING SIMILARITY SCORES")
print("=" * 70)

test_queries = [
    "programming languages",
    "AI and machine learning",
    "cooking recipes"  # Unrelated query
]

for query in test_queries:
    results = collection.query(
        query_texts=[query],
        n_results=1
    )
    
    similarity = 1 - results['distances'][0][0]
    doc = results['documents'][0][0]
    
    print(f"\nQuery: '{query}'")
    print(f"Best match: {doc[:60]}...")
    print(f"Similarity: {similarity:.3f}")
    
    if similarity > 0.7:
        print("→ High confidence match!")
    elif similarity > 0.5:
        print("→ Moderate match")
    else:
        print("→ Low confidence, might not be relevant")

# ============================================================
# STEP 5: Update and delete
# ============================================================

print("\n" + "=" * 70)
print("UPDATE & DELETE OPERATIONS")
print("=" * 70)

# Update a document
collection.update(
    ids=["doc_0"],
    documents=["Python is an amazing programming language for AI, ML, and web dev"]
)
print("✅ Updated doc_0")

# Delete a document
collection.delete(ids=["doc_4"])
print("✅ Deleted doc_4")

# Check count
print(f"\nTotal documents: {collection.count()}")