import os
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# ============================================================
# SETUP: Load embedding model
# ============================================================

print("Loading embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("✅ Model loaded!\n")

# ============================================================
# EXPERIMENT 1: What do embeddings look like?
# ============================================================

print("="*70)
print("EXPERIMENT 1: Embedding Structure")
print("="*70)

text = "Artificial intelligence is fascinating"
embedding = model.encode(text)

print(f"Text: {text}")
print(f"Embedding shape: {embedding.shape}")
print(f"First 10 values: {embedding[:10]}")
print(f"Type: {type(embedding)}")

# ============================================================
# EXPERIMENT 2: Semantic Similarity
# ============================================================

print("\n" + "="*70)
print("EXPERIMENT 2: Semantic Similarity")
print("="*70)

sentences = [
    "I love programming in Python",
    "Python is my favorite programming language",
    "The weather is nice today",
    "I enjoy coding with Python",
    "It's a sunny day outside"
]

# Create embeddings for all sentences
embeddings = model.encode(sentences)

# Calculate similarity matrix
similarity_matrix = cosine_similarity(embeddings)

print("\nSimilarity Matrix:")
print("(1.0 = identical, 0.0 = completely different)\n")

for i, sent1 in enumerate(sentences):
    print(f"\n{i+1}. {sent1}")
    for j, sent2 in enumerate(sentences):
        if i != j:  # Skip self-comparison
            score = similarity_matrix[i][j]
            print(f"   vs {j+1}: {score:.3f}")

# ============================================================
# EXPERIMENT 3: Finding Similar Sentences
# ============================================================

print("\n" + "="*70)
print("EXPERIMENT 3: Search for Similar Sentences")
print("="*70)

query = "I like Python programming"
query_embedding = model.encode([query])

# Calculate similarity with all sentences
similarities = cosine_similarity(query_embedding, embeddings)[0]

# Sort by similarity
ranked_indices = np.argsort(similarities)[::-1]  # Descending order

print(f"\nQuery: {query}")
print("\nMost similar sentences:")

for rank, idx in enumerate(ranked_indices, 1):
    print(f"{rank}. {sentences[idx]} (similarity: {similarities[idx]:.3f})")

# ============================================================
# EXPERIMENT 4: Use Case - FAQ Matching
# ============================================================

print("\n" + "="*70)
print("EXPERIMENT 4: FAQ Matching (Real Use Case)")
print("="*70)

faqs = [
    "How do I reset my password?",
    "What are the shipping costs?",
    "How can I track my order?",
    "What is your return policy?",
    "How do I contact customer support?"
]

faq_embeddings = model.encode(faqs)

# User asks a question
user_question = "I forgot my password, what should I do?"
user_embedding = model.encode([user_question])

# Find most similar FAQ
similarities = cosine_similarity(user_embedding, faq_embeddings)[0]
best_match_idx = np.argmax(similarities)

print(f"User Question: {user_question}")
print(f"\nBest Match: {faqs[best_match_idx]}")
print(f"Similarity Score: {similarities[best_match_idx]:.3f}")

if similarities[best_match_idx] > 0.5:  # Threshold
    print("\n✅ High confidence match - show this FAQ answer")
else:
    print("\n⚠️ Low confidence - route to human support")