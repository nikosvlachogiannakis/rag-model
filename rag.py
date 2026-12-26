import requests
import numpy as np
from pathlib import Path

OLLAMA = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen3:4b-instruct"


# Step 0: Models

def embed(texts):
    r = requests.post(f"{OLLAMA}/api/embed", 
                      json={"model": EMBED_MODEL, 
                            "input": texts})
    return np.array(r.json()["embeddings"])


def ask_llm(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", 
                      json={"model": CHAT_MODEL, 
                            "stream": False, 
                            "messages": [{"role": "user", "content": prompt}]})
    return r.json()["message"]["content"]


# ask_llm("What is the capital of Sweden?")


# Step 1: Chunks

chunks = []
for file in Path("docs").glob("*.md"):
    chunks += [p.strip() 
               for p in file.read_text(encoding="utf-8").split("\n\n") 
               if p.strip()]


# Step 2: Embedding

chunk_vectors = embed(chunks)
print(f"Indexed {len(chunks)} chunks\n")


# Step 3: Searching

def retrieve(question, k=3):
    q = embed([question])[0]
    scores = chunk_vectors @ q / (np.linalg.norm(chunk_vectors, axis=1) * np.linalg.norm(q))
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]


# Step 4: Prompt (Call the LLM)

while True:
    question = input("Ask a question: ")
    context = "\n\n".join(retrieve(question))
    # print(context)
    prompt = f"""Answer the question using ONLY the context below.
    If the answer isn't in the context, say "I don't know".
    
    Context: {context}
    
    Question: {question}"""
    print("\n" + ask_llm(prompt) + "\n")


# Example Questions

# What's the alarm code?
# Who do i call if the espresso machine breaks?
# Can ii bring my dog inside?
# How much PTO do i get?
# What's the signature drink?
# Is the cafe open on Christmas?