# Agentic Research Assistant

An AI-powered research assistant that intelligently answers user queries by dynamically routing them to either a local Vector Database (built from your documents) or a Web Search. It retrieves relevant context and uses a Large Language Model (LLM) to generate a comprehensive, context-aware response.

## Features

- **Intelligent Query Routing:** Automatically decides whether to search the local knowledge base or the web based on the user's question.
- **Document Processing:** Loads, chunks, and embeds PDF documents (default: "Attention is All You Need" paper).
- **Vector Database Retrieval:** Uses ChromaDB to efficiently search and retrieve relevant context from local documents.
- **Web Search:** Integrates with web search APIs (e.g., Tavily) to fetch up-to-date information when local data isn't sufficient.
- **Response Generation:** Leverages advanced LLMs to generate accurate and concise answers based on the retrieved context.

## Project Structure

- `main.py`: The entry point of the application. Coordinates the setup of the vector store and the execution pipeline.
- `document_processor.py`: Handles loading, chunking, and embedding of PDF files.
- `vectorstore.py`: Manages the vector database for storing and querying document embeddings.
- `router.py`: Contains the logic to route a query to either the `vectorstore` or the web.
- `retriever.py`: Retrieves information from the selected source based on the query.
- `generator.py`: Takes the user's query and the retrieved context to generate the final response.

## Setup Instructions

1. **Clone the repository** (if applicable).

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your necessary API keys (e.g., Groq, Google GenAI, Tavily, OpenAI).
   ```env
   # Example .env file
   # GROQ_API_KEY=your_groq_api_key
   # TAVILY_API_KEY=your_tavily_api_key
   # GOOGLE_API_KEY=your_google_api_key
   ```

5. **Prepare Data:**
   Ensure you have a `data` folder in the root directory and place your PDF file there (default expects `Attention-is-all-you-need-Paper.pdf`).

## Usage

Run the main script to start the interactive assistant:

```bash
python main.py
```

The system will first load and process the document into the vector store. Once ready, it will prompt you to enter your question:

```
-------------Loading and processing PDF---------
VectorStore is ready
 Ask Your Question: 
>>> What is self-attention?
```

The assistant will then route the query, retrieve the context, and provide an AI-generated response.
