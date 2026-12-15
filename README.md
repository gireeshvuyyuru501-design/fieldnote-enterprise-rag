# Fieldnote · Local PDF assistant

Ask questions about a PDF and check the answer against the original page. Fieldnote runs locally with Python, FastAPI, Ollama and ChromaDB.

![Fieldnote workspace with a three-page handbook and a laptop replacement question](docs/screenshots/workspace.webp)

## Quick start on Windows

Windows with Python 3.11 or 3.12 and Ollama installed. Start Ollama and run Start.cmd in the extracted folder. The launcher checks packages and downloads models as needed, so allow internet access for setup. Open http://127.0.0.1:8012 once Uvicorn starts. Stop with Ctrl+C.

Select Index sample handbook, then ask “How many vacation days do full-time employees get?” Check page 2 for 15 days. Page 1 covers meals, page 3 covers laptops. Use Add PDF for trusted searchable files only. Encrypted PDFs and image-only scans are unsupported. Some pages may have no extractable text. Limits are 10 MB, 100 pages and 300 chunks.

## Design
FastAPI extracts text with pypdf into overlapping chunks within each page. Ollama embeds each chunk with nomic-embed-text. ChromaDB returns up to four cosine matches across all documents. Llama 3.2 3B generates an answer and one quote. The server checks the quote against the selected chunk. This does not verify every claim. A failed quote check can hide a relevant answer. Page numbers count from the first PDF page. Timings include retrieval and generation. SQLite saves history for review, showing the last 50 entries. Questions are independent.

## Manual setup inside a virtual environment
    python -m pip install -r requirements.txt
    ollama pull nomic-embed-text
    ollama pull llama3.2:3b
    python -m unittest
    python app.py

Tests use actual PDF parsing and ChromaDB with simulated Ollama responses. API docs at /docs. No paid API key. Local single-user demo with no authentication. Use fictional data. Extracted text, embeddings and history persist unencrypted under data/. To reset, stop the app and move that folder out of the project. Keep it private. No Azure or Copilot Studio deployment included.
Version 3.1 adds a word overlap fallback that displays a source sentence, not a generated answer. It may miss paraphrases or return a related passage. Inspect the cited context.

## Earlier prototype

The first policy assistant selected a predefined policy. The current workspace above retrieves passages from uploaded PDFs.

![Earlier policy selector displaying the vacation allowance and leave request rules](docs/screenshots/prototype.webp)
