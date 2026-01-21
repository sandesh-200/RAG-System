# RAG System - Document Question Answering

A production-ready Retrieval-Augmented Generation (RAG) system that enables intelligent question-answering over uploaded documents. Built with FastAPI backend and React frontend, leveraging vector similarity search and Google's Gemini LLM for accurate, context-aware responses.

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [System Demonstration](#system-demonstration)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Troubleshooting](#troubleshooting)

## Features

- **Document Upload**: Support for PDF, TXT, and MD file formats
- **Intelligent Text Chunking**: Automatic document segmentation with overlap for context preservation
- **Vector Embeddings**: Uses `all-MiniLM-L6-v2` model for semantic text representation
- **PostgreSQL Vector Storage**: Efficient similarity search using pgvector extension
- **Smart Query Processing**: 
  - Query expansion for short questions
  - Vector similarity search with configurable thresholds
  - Keyword fallback for edge cases
- **LLM Integration**: Google Gemini Flash for natural language answer generation
- **Modern UI**: Clean, responsive React interface with TailwindCSS
- **Source Attribution**: View matched document chunks for transparency

## Architecture

```
┌─────────────┐
│   Frontend  │ (React + Vite)
│  (Port 5173)│
└──────┬──────┘
       │ HTTP
       ▼
┌─────────────┐
│   Backend   │ (FastAPI)
│  (Port 8000)│
└──────┬──────┘
       │
       ├──► PostgreSQL (pgvector)
       │    - Document chunks
       │    - Vector embeddings
       │
       └──► Google Gemini API
            - Answer generation
```

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL with pgvector extension
- **Embeddings**: Sentence Transformers (`all-MiniLM-L6-v2`)
- **LLM**: Google Gemini Flash
- **ORM**: SQLAlchemy
- **Text Extraction**: PyPDF2, python-docx

### Frontend
- **Framework**: React 19
- **Build Tool**: Vite
- **Styling**: TailwindCSS
- **HTTP Client**: Fetch API

## System Demonstration

### 1. Document Upload Interface
Users can upload PDF, TXT, or MD files through a clean drag-and-drop interface.
![Upload Interface](./images/img1.png)
![Upload Interface](./images/img2.png)
![Upload Interface](./images/img3.png)


## Prerequisites

- **Python**: 3.8 or higher
- **Node.js**: 16.x or higher
- **PostgreSQL**: 12 or higher with pgvector extension
- **Google Gemini API Key**: [Get one here](https://makersuite.google.com/app/apikey)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd rag_system
```

### 2. Backend Setup

```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
cd frontend
npm install
cd ..
```

### 4. Database Setup

```bash
# Install PostgreSQL and create database
createdb rag_database

# Enable pgvector extension
psql -d rag_database -c "CREATE EXTENSION vector;"
```

## Configuration

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/rag_database
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace:
- `username` and `password` with your PostgreSQL credentials
- `your_gemini_api_key_here` with your actual Gemini API key

## Usage

### Start the Backend

```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Run FastAPI server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`

### Start the Frontend

```bash
cd frontend
npm run dev
```

Frontend will be available at `http://localhost:5173`

### Using the Application

1. **Upload a Document**
   - Open `http://localhost:5173` in your browser
   - Click the upload area or drag and drop a PDF, TXT, or MD file
   - Click "Upload" and wait for processing
   - Note the Document ID displayed after successful upload

2. **Ask Questions**
   - After upload, you'll be redirected to the chat interface
   - Type your question in the input field
   - Press Enter or click Send
   - View the AI-generated answer and source chunks

## API Documentation

### Upload Endpoint

**POST** `/upload/`

Upload and process a document.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (PDF, TXT, or MD)

**Response:**
```json
{
  "document_id": "uuid-string",
  "filename": "example.pdf",
  "total_chunks": 45,
  "embedding_model": "all-MiniLM-L6-v2",
  "embedding_dimension": 384
}
```

### Query Endpoint

**POST** `/query`

Query a document with a question.

**Request:**
```json
{
  "document_id": "uuid-string",
  "question": "What is machine learning?"
}
```

**Response:**
```json
{
  "query": "What is machine learning?",
  "document_id": "uuid-string",
  "answer": "Machine learning is...",
  "matched_chunks": [
    {
      "text": "chunk content",
      "distance": 0.234,
      "rank": 1
    }
  ],
  "total_matches": 5,
  "search_method": "vector_search"
}
```

## Project Structure

```
rag_system/
├── backend/
│   ├── core/
│   │   ├── config.py          # Configuration and environment variables
│   │   └── database.py        # Database connection setup
│   ├── routes/
│   │   ├── upload.py          # Document upload endpoint
│   │   └── query.py           # Question answering endpoint
│   ├── services/
│   │   ├── embedding_service.py    # Text embedding generation
│   │   ├── llm_service.py          # Gemini LLM integration
│   │   ├── prompt_service.py       # RAG prompt construction
│   │   ├── retrieval_service.py    # Vector similarity search
│   │   ├── text_chunker.py         # Document chunking logic
│   │   └── vector_store.py         # Vector database operations
│   ├── utils/
│   │   ├── file_handle.py          # File upload handling
│   │   └── text_extraction.py      # PDF/TXT/MD text extraction
│   └── main.py                     # FastAPI application entry point
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── MessageBubble.jsx   # Chat message component
│   │   │   └── SourceChunks.jsx    # Source attribution display
│   │   ├── pages/
│   │   │   ├── UploadPage.jsx      # Document upload UI
│   │   │   └── ChatPage.jsx        # Question answering UI
│   │   └── App.jsx                 # Main application component
│   ├── package.json
│   └── vite.config.js
├── uploads/                        # Uploaded documents storage
├── images/                         # README demonstration images
├── .env                            # Environment variables
└── README.md                       # This file
```

## How It Works

### 1. Document Ingestion Pipeline

```
Upload File → Extract Text → Chunk Text → Generate Embeddings → Store in PostgreSQL
```

- **Text Extraction**: PyPDF2 for PDFs, direct read for TXT/MD
- **Chunking**: Splits text into 500-character chunks with 50-character overlap
- **Embeddings**: Generates 384-dimensional vectors using `all-MiniLM-L6-v2`
- **Storage**: Stores chunks and embeddings in PostgreSQL with pgvector

### 2. Query Processing Pipeline

```
User Question → Embed Query → Vector Search → Retrieve Chunks → Build Prompt → Generate Answer
```

- **Query Embedding**: Converts question to 384-dimensional vector
- **Similarity Search**: Uses cosine similarity to find relevant chunks
- **Smart Strategies**:
  - Short queries (≤4 words): Query expansion with variations
  - No matches: Keyword fallback search
  - Threshold filtering: Configurable similarity thresholds
- **Answer Generation**: Gemini Flash generates contextual answers from retrieved chunks

### 3. Vector Similarity Search

The system uses PostgreSQL's pgvector extension for efficient similarity search:

```sql
SELECT chunk_text, 
       1 - (embedding <=> query_embedding) AS similarity
FROM document_chunks
WHERE document_id = ?
ORDER BY embedding <=> query_embedding
LIMIT 5
```

## Troubleshooting

### Backend Issues

**Database Connection Error**
- Verify PostgreSQL is running
- Check `DATABASE_URL` in `.env`
- Ensure pgvector extension is installed: `CREATE EXTENSION vector;`

**Gemini API Error**
- Verify `GEMINI_API_KEY` is correct
- Check API quota and rate limits
- Ensure internet connectivity

**Import Errors**
- Activate virtual environment: `venv\Scripts\activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend Issues

**CORS Error**
- Ensure backend is running on port 8000
- Check CORS configuration in `backend/main.py`

**Build Errors**
- Delete `node_modules` and `package-lock.json`
- Run `npm install` again
- Clear Vite cache: `npm run dev -- --force`

### Common Issues

**No Answers Returned**
- Check if document was uploaded successfully
- Verify document_id is correct
- Try rephrasing the question
- Check backend logs for errors

**Slow Response Times**
- Large documents create more chunks (slower search)
- Gemini API latency varies
- Consider implementing caching for repeated queries

## License

This project is provided as-is for educational and development purposes.

## Support

For issues and questions, please check the troubleshooting section or review the backend logs for detailed error messages.
