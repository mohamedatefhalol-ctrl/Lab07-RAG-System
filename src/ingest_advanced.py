
import chromadb
from chromadb.utils import embedding_functions
import requests
import re
from pathlib import Path

# 1. Connect to ChromaDB
DB_PATH = Path(__file__).resolve().parent.parent / "db_advanced"

client = chromadb.PersistentClient(path=str(DB_PATH))

# 2. Initialize the embedding model
print("Initializing Ollama embedding function...")

ef = embedding_functions.OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url="http://localhost:11434/api/embeddings"
)

collection = client.get_or_create_collection(
    name="frankenstein",
    embedding_function=ef
)

# 3. Download Frankenstein
url = "https://www.gutenberg.org/cache/epub/84/pg84.txt"

print("Downloading Frankenstein...")

response = requests.get(url, timeout=60)
response.raise_for_status()
text = response.text

# 4. Remove Gutenberg header and footer
start_marker = re.search(
    r"\*\*\* START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*",
    text,
    re.IGNORECASE
)

end_marker = re.search(
    r"\*\*\* END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*",
    text,
    re.IGNORECASE
)

if start_marker and end_marker:
    text = text[start_marker.end():end_marker.start()]
else:
    raise ValueError("Gutenberg book markers not found.")

# Remove unnecessary whitespace
text = re.sub(r"\s+", " ", text).strip()

# 5. Split the book into overlapping chunks
def chunk_text(text, chunk_size=250, overlap=50):

    words = text.split()
    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(words), step):

        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end])

        if chunk:
            chunks.append(chunk)

        if end == len(words):
            break

    return list(dict.fromkeys(chunks))


chunks = chunk_text(text)

print(f"Total unique chunks: {len(chunks)}")

# 6. Store chunks in ChromaDB
batch_size = 50

for i in range(0, len(chunks), batch_size):

    batch_docs = chunks[i:i + batch_size]

    batch_ids = [
        f"frankenstein_{j}"
        for j in range(i, i + len(batch_docs))
    ]

    collection.upsert(
        documents=batch_docs,
        ids=batch_ids
    )

    print(f"Ingested {i + len(batch_docs)}/{len(chunks)} chunks")

# 7. Verify the database
print("Ingestion completed successfully!")
print(f"Total stored documents: {collection.count()}")
print("Database saved to db_advanced/")
