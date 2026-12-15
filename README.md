# Lab 7 - Retrieval-Augmented Generation (RAG)

## Student Information

- **Name:** Mohamed Atef Anas
- **Student ID:** 231001404
- **Course:** MLOps
- **Assignment:** Lab 7 - RAG System

## Contributor Attribution

- Original implementation: Anonymous Contributor
- Documentation updates: Mohamed Atef Anas
- Original contribution history is preserved in Git.

## Project Overview

This project implements two Retrieval-Augmented Generation (RAG) systems using local AI models, ChromaDB, Ollama, and Gradio.

RAG retrieves relevant information from a knowledge base and provides it to a language model to generate context-based answers.

## Technologies Used

- Python
- Ollama
- ChromaDB
- Gradio
- Requests
- Nomic Embed Text
- Qwen 3.5 4B
- Git and GitHub

## System Pipeline

```text
User Question
      |
      v
Embedding
      |
      v
Vector Database Search
      |
      v
Context Retrieval
      |
      v
Language Model
      |
      v
Generated Answer
```

## Part 1: Simple RAG

The Simple RAG system answers questions using a small knowledge base containing company information.

### Features

- Retrieve relevant company information.
- Generate context-based answers.
- Display the retrieved context.
- Handle questions with unavailable information.

### Original Interface

![Simple RAG Interface](screenshots/The_Original_Simple_RAG_API.png)

### Test 1: Company Founder

**Question:** Who founded TechFlow?

**Answer:** Jane Doe.

![Founder](screenshots/simple_founder.png)

### Test 2: Coffee Machine Code

**Question:** What is the office coffee machine code?

**Answer:** 1234.

![Coffee Code](screenshots/simple_coffee_code.png)

### Test 3: CEO's Dog Name

**Question:** What is the CEO's dog name?

**Answer:** Sparky.

![Dog Name](screenshots/simple_dog_name.png)

### Test 4: Password Reset

**Question:** How can I reset my password?

**Answer:** Contact IT at extension 5555.

![Password Reset](screenshots/simple_password.png)

### Test 5: Unknown Information

**Question:** Where is TechFlow located?

The system correctly reports that the location is not available in the provided context.

![Unknown Question](screenshots/simple_unknown.png)

## Part 2: Advanced RAG

The Advanced RAG system uses the Frankenstein novel by Mary Shelley as its knowledge base.

### Features

- Automatic book downloading.
- Text preprocessing.
- Text chunking with overlap.
- Duplicate chunk removal.
- Semantic embeddings using Nomic Embed Text.
- Persistent vector storage using ChromaDB.
- Answer generation using Qwen 3.5 4B.
- Interactive Gradio interface.
- Retrieved context visualization.

### Database Ingestion

The book was processed into 375 unique text chunks and successfully stored in ChromaDB during the original project testing.

### Test 1: Victor Frankenstein

![Victor Frankenstein](screenshots/advanced_victor.png)

### Test 2: Henry Clerval

![Henry Clerval](screenshots/advanced_henry.png)

### Test 3: Elizabeth Lavenza

![Elizabeth Lavenza](screenshots/advanced_elizabeth.png)

### Test 4: Robert Walton

![Robert Walton](screenshots/advanced_walton.png)

### Test 5: Unknown Information

**Question:** What is Victor Frankenstein's phone number?

**Answer:** The information is not available in the provided context.

![Unknown Information](screenshots/advanced_unknown.png)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mohamedatefhalol-ctrl/Lab07-RAG-System.git
cd Lab07-RAG-System
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows CMD:

```cmd
.venv\Scripts\activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install Ollama

Download Ollama from:

https://ollama.com/download

### 6. Download the Required Advanced RAG Models

```bash
ollama pull nomic-embed-text
ollama pull qwen3.5:4b
```

Ensure Ollama is running before starting the applications.

## Run Simple RAG

Create the simple vector database:

```bash
python src/ingest.py
```

Launch the application:

```bash
python app/main_simple.py
```

Open the application using the URL displayed in the terminal.

## Run Advanced RAG

Create the advanced vector database:

```bash
python src/ingest_advanced.py
```

Launch the application:

```bash
python app/main_advanced.py
```

Open the advanced application:

http://localhost:8001

## Project Structure

```text
Lab07-RAG-System/
|-- app/
|   |-- main_simple.py
|   |-- main_advanced.py
|-- src/
|   |-- ingest.py
|   |-- ingest_advanced.py
|   |-- inspect_db.py
|-- docs/
|   |-- company_policy.txt
|-- screenshots/
|-- requirements.txt
|-- vectordb.py
|-- .gitignore
|-- README.md
```

## Results

The following results were documented during the original project testing:

- Simple RAG successfully retrieved company information.
- Advanced RAG successfully indexed 375 unique text chunks.
- Both applications successfully launched using Gradio.
- Both systems demonstrated context-based question answering.
- Both systems demonstrated the ability to reject questions with unavailable information.

## Limitations

Generated answers may contain factual errors or misinterpretations of the retrieved context. RAG reduces hallucinations but does not eliminate them completely.

## Data Source

Frankenstein by Mary Shelley:

https://www.gutenberg.org/ebooks/84

## Conclusion

This project demonstrates how Retrieval-Augmented Generation combines semantic search, vector databases, and local language models to provide context-based answers without requiring model fine-tuning.