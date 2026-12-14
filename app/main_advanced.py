
import gradio as gr
import requests
import chromadb
from chromadb.utils import embedding_functions
from pathlib import Path

# 1. Connect to the vector database
DB_PATH = Path(__file__).resolve().parent.parent / "db_advanced"
client = chromadb.PersistentClient(path=str(DB_PATH))

# 2. Load the embedding model
ef = embedding_functions.OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url="http://localhost:11434/api/embeddings"
)

# 3. Load the existing collection
collection = client.get_collection(
    name="frankenstein",
    embedding_function=ef
)

# 4. Advanced RAG function
def query_advanced(question):

    if not question.strip():
        return "Please enter a question.", ""

    context = ""

    try:
        # Retrieve relevant chunks
        results = collection.query(
            query_texts=[question],
            n_results=min(6, collection.count())
        )

        documents = results["documents"][0]

        # Remove duplicate chunks
        unique_documents = list(dict.fromkeys(documents))

        # Select up to 3 unique chunks
        context = "\n\n".join(unique_documents[:3])

        # Create an improved prompt
        prompt = f"""
Answer the question using ONLY the provided context.

Rules:
- Give a clear and accurate answer.
- Do not invent information.
- Do not confuse different characters.
- If the answer is not in the context, say:
  The information is not available in the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

        # Generate the answer using Qwen
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen3.5:4b",
                "prompt": prompt,
                "stream": False,
                "think": False,
                "options": {
                    "temperature": 0.1,
                    "num_predict": 512,
                    "num_ctx": 4096
                }
            },
            timeout=180
        )

        response.raise_for_status()

        # Extract the generated answer
        answer = response.json().get("response", "").strip()

        if not answer:
            answer = "The model returned an empty response. Please try again."

        return answer, context

    except Exception as e:
        return f"Error: {str(e)}", context


# 5. Create the Gradio interface
gui = gr.Interface(
    fn=query_advanced,
    inputs=gr.Textbox(
        label="Question",
        placeholder="Ask a question about Frankenstein..."
    ),
    outputs=[
        gr.Textbox(label="Answer", lines=5),
        gr.Textbox(label="Context Used", lines=20)
    ],
    title="Frankenstein - Advanced RAG",
    description=(
        "Advanced RAG using Nomic Embed Text, "
        "ChromaDB and Qwen 3.5 4B."
    )
)

# 6. Start the application
gui.launch(server_port=8001)
