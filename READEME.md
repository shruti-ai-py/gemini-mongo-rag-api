Gemini MongoDB RAG API

A FastAPI backend that accepts PDF uploads, splits extracted text into 500-character chunks, generates vector embeddings with Google Gemini (gemini-embedding-001), stores chunks in MongoDB Atlas, and answers questions using NumPy cosine similarity and gemini-3.5-flash-lite with filename and page citations.

Tech Stack

• Python & FastAPI
• Google Gemini SDK (google-genai)
• MongoDB Atlas (pymongo)
• pypdf & numpy

Endpoints

• GET / — Health check confirming the API is running.
• POST /upload-pdf — Uploads a PDF file, extracts text page by page, embeds each chunk, and saves chunks in MongoDB Atlas.
• POST /ask-pdf — Accepts JSON {"question": "..."}, finds the highest-scoring chunk via cosine similarity, and returns filename, page, and a grounded answer.

Environment Variables

Create a .env file locally (or add these keys in Render):
• GEMINI_API_KEY — Your Google AI Studio API key.
• MONGODB_URI — Your MongoDB Atlas connection string.

Run Locally

1. Create and activate a virtual environment.
2. Run pip install -r requirements.txt.
3. Add GEMINI_API_KEY and MONGODB_URI to .env.
4. Run uvicorn main:app --reload and open http://127.0.0.1:8000/docs.