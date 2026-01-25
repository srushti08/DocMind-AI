# DocMind AI
DocMind AI is a command-line based Retrieval-Augmented Generation (RAG) system that enables question answering over PDF documents. It leverages Google Gemini embeddings and MongoDB Atlas Vector Search to retrieve relevant document chunks and generate accurate, context-aware responses.

The project has the following features :

- Load and process PDF documents

- Split documents into manageable text chunks

- Generate vector embeddings using Google Gemini

- Store embeddings in MongoDB Atlas Vector Search

- Retrieve relevant chunks using semantic similarity

- Generate final answers using Gemini LLM

- Fully CLI based execution


## Architecture Diagram



<img width="585" height="185" alt="image" src="https://github.com/user-attachments/assets/580328cc-c4b2-4cfe-a7e7-8574dd809527" />

## Technologies Used
- Python

- Google Gemini API

- MongoDB Atlas (Vector Search)

- LangChain (PDF loading & text splitting)

- PyMongo

- dotenv
## Project Structure
<img width="640" height="254" alt="image" src="https://github.com/user-attachments/assets/226eb650-3ad7-4fe7-8653-f8df63f3f4e8" />


## File-wise Explanation

### ingestion.py
Handles PDF ingestion and chunking.

- Loads PDF using PyPDFLoader

- Splits text using RecursiveCharacterTextSplitter

- Chunk size: 400

- Overlap: 50

### service.py (Gemini Service)

Handles interaction with Google Gemini.

Features:

- Generates embeddings for documents and queries

- Generates final answers using Gemini LLM

Models Used:

- Embedding model: text-embedding-004

- Chat model: gemini-2.5-flash-lite

### database.py (MongoDB Manager)

Handles MongoDB operations.

Responsibilities:

- Insert document embeddings

- Create vector search index

- Perform vector similarity search using $vectorSearch

- Similarity Metric: Cosine similarity
- Vector Dimensions: 768

### main.py

The main RAG pipeline executed from terminal.

Steps:

- Accepts PDF URL and user query

- Processes PDF into chunks

- Generates embeddings and stores them

- Creates MongoDB vector index

- Performs vector search

- Generates final answer using Gemini

### config.py

Manages environment variables and constants.

Environment Variables Required:

- GEMINI_API_KEY

- MONGO_URI

## How to Run the Project

### Install Dependencies

- `pip install -r requirements.txt`
### Set Environment Variables

- Update the .env file with appropriate keys:

  - GEMINI_API_KEY=your_gemini_api_key
  - MONGO_URI=your_mongodb_atlas_uri

### Run the Application
- `python main.py --pdf "<PDF_URL>" --query "<Your Question>"`

- Example:
  - `python main.py --pdf "https://example.com/sample.pdf" --query "What is machine learning?"`

### Sample Output
<img width="604" height="254" alt="image" src="https://github.com/user-attachments/assets/a60ab47b-e531-4ac6-b91a-accfce2ffae6" />

## Key Highlights

- Semantic search using vector embeddings

- PDF-based question answering

- Gemini-powered embeddings & responses

- MongoDB Atlas Vector Search

- CLI based execution

## Future Enhancements

- Avoid re-ingesting same PDF repeatedly

- Add metadata filtering

- Build a web UI (Flask / Streamlit)

- Support multiple PDFs
