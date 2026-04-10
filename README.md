# AI ChatBot - Leo

A modern, full-stack AI chatbot application with Retrieval-Augmented Generation (RAG) capabilities. Built with Next.js 16, FastAPI, and LangChain.

![Next.js](https://img.shields.io/badge/Next.js-16-black?logo=next.js)
![React](https://img.shields.io/badge/React-19-61dafb?logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178c6?logo=typescript)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10-3776ab?logo=python)

## Features

- **Real-time Chat** - WebSocket-based communication for instant responses
- **RAG-Powered Responses** - Retrieval-Augmented Generation using FAISS vector store
- **Chat History** - Persistent conversation history with localStorage
- **Modern UI** - Beautiful, responsive design with Tailwind CSS
- **Context-Aware** - Uses knowledge base documents for informed responses

## Architecture

```
AI ChatBot
├── Frontend (Next.js 16 + React 19 + TypeScript)
│   ├── Real-time WebSocket client
│   ├── Chat history management
│   └── Responsive UI with Tailwind CSS v4
│
└── Backend (FastAPI + Python)
    ├── WebSocket endpoint (/ws/chat)
    ├── RAG Engine with LangChain
    ├── FAISS vector store
    └── MiniMax M2.5 LLM via OpenRouter
```

## Tech Stack

### Frontend
- **Framework**: Next.js 16 (App Router)
- **Language**: TypeScript 5
- **Styling**: Tailwind CSS v4
- **Icons**: Lucide React
- **Charts**: Recharts

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **AI/ML**:
  - LangChain for orchestration
  - FAISS for vector storage
  - Sentence Transformers (all-MiniLM-L6-v2) for embeddings
  - MiniMax M2.5 via OpenRouter API

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- Python 3.10+
- OpenRouter API key (or other LLM provider)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   Create a `.env` file in the `backend` directory:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   ```

5. Run the FastAPI server:
   ```bash
   python -m uvicorn app.main:app --reload
   ```

   The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:3000`

## Project Structure

```
AI_Chatbot/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application & WebSocket endpoint
│   │   ├── services/
│   │   │   └── nlp.py           # RAG and NLP engine
│   │   └── data/
│   │       └── knowledge.txt    # Knowledge base for RAG
│   ├── .env                     # Environment variables
│   ├── requirements.txt         # Python dependencies
│   └── test_ws.py               # WebSocket test script
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── chat/            # Chat page component
│   │   │   ├── dashboard/       # Dashboard page
│   │   │   ├── globals.css      # Global styles
│   │   │   ├── layout.tsx       # Root layout
│   │   │   └── page.tsx         # Home page
│   │   └── components/          # Reusable UI components
│   ├── public/                  # Static assets
│   ├── package.json
│   └── next.config.ts
│
├── Internship_Review_Prep.md    # Internship documentation
└── README.md
```

## API Endpoints

### WebSocket

- **Endpoint**: `ws://localhost:8000/ws/chat`
- **Method**: WebSocket
- **Request**: JSON array of messages
  ```json
  [
    {"role": "user", "content": "Hello!"},
    {"role": "assistant", "content": "Hi there!"},
    {"role": "user", "content": "How are you?"}
  ]
  ```
- **Response**: Plain text response from the AI

### REST

- **GET /** - Health check endpoint
  ```json
  { "message": "AI ChatBot Backend is running..." }
  ```

## RAG Engine

The RAG (Retrieval-Augmented Generation) engine works as follows:

1. **Document Loading**: Loads knowledge from `backend/app/data/knowledge.txt`
2. **Text Splitting**: Splits documents into 500-character chunks with 50-character overlap
3. **Embedding**: Uses Sentence Transformers (all-MiniLM-L6-v2) to create embeddings
4. **Vector Storage**: Stores embeddings in FAISS for efficient similarity search
5. **Retrieval**: Finds top 3 most relevant chunks for each query
6. **Generation**: MiniMax M2.5 generates responses using retrieved context

## Customization

### Adding Knowledge

Add your documents to `backend/app/data/knowledge.txt` or modify the `RAGEngine` class to load from multiple files.

### Changing the LLM

Edit `backend/app/services/nlp.py` to use a different model:

```python
self.llm = ChatOpenAI(
    model='your-preferred-model',
    api_key=os.getenv("YOUR_API_KEY"),
    base_url="https://your-api-endpoint.com"
)
```

## Development

### Running Tests

```bash
# Backend
cd backend
python test_ws.py

# Frontend
cd frontend
npm run lint
```

### Building for Production

```bash
# Frontend
cd frontend
npm run build
npm start

# Backend
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Troubleshooting

**WebSocket Connection Failed**
- Ensure the backend server is running on port 8000
- Check that CORS is properly configured

**API Errors**
- Verify your `OPENROUTER_API_KEY` is set correctly
- Check the `.env` file location and format

**Vector Store Issues**
- Ensure `knowledge.txt` exists in `backend/app/data/`
- Check that sentence-transformers is properly installed

## License

This project is created as an internship project by Pradeep Reddy (2026).

## Acknowledgments

- Built with [Next.js](https://nextjs.org/)
- Powered by [FastAPI](https://fastapi.tiangolo.com/)
- AI capabilities by [LangChain](https://python.langchain.com/)
