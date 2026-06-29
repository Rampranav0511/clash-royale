# RAG Pipeline — Semantic Search

A Retrieval Augmented Generation pipeline built from scratch in Python — no LangChain, no LlamaIndex.

Embeds a knowledge base using SentenceTransformers, computes cosine similarity manually with NumPy to retrieve the most relevant chunk, and passes it to Gemini 2.5 Flash to generate a grounded answer.

## Stack
- `sentence-transformers` — `all-MiniLM-L6-v2` for embeddings
- `numpy` — manual cosine similarity
- `google-genai` — Gemini 2.5 Flash for answer generation

## Setup

```bash
pip install sentence-transformers google-genai numpy
```

Set your Gemini API key:
```bash
export lmao="your_api_key_here"
```

Then run:
```bash
python haha.py
```

## How it works

1. Encodes all document chunks and the query into vectors
2. Computes cosine similarity between the query and every chunk
3. Retrieves the highest scoring chunk
4. Feeds it to Gemini as context to generate an answer grounded in the data — not the LLM's training knowledge