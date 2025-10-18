# HealthSearch API

A simple and powerful API for storing and searching patient medical notes using AI-powered semantic search.

##  What Does This Project Do?

This project helps you:
- **Store** patient medical notes with patient IDs
- **Search** for relevant notes using natural language queries
- **Find** similar medical records even if exact words don't match

For example, if you search for "high temperature", the system can find notes mentioning "fever" because it understands the meaning, not just the words.

##  Project Structure

```
healthsearch/
├── app/
│   ├── api/
│   │   └── routes.py          # API endpoints (add notes, search)
│   ├── core/
│   │   ├── auth.py            # Security and token verification
│   │   └── config.py          # Settings and environment variables
│   ├── models/
│   │   └── schemas.py         # Data models for requests/responses
│   ├── services/
│   │   ├── embedding.py       # Converts text to numbers for AI search
│   │   └── store_inmemory.py  # Stores notes in memory
│   ├── tests/
│   │   └── test_basic.py      # Tests to verify everything works
│   └── main.py                # Main application entry point
├── .env.example               # Example environment variables
├── requirements.txt           # Required Python packages
└── README.md                  # This file
```

##  How to Set Up and Run

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed on your computer.

### Step 2: Clone or Download the Project
Download this project to your computer.

### Step 3: Install Required Packages
Open your terminal in the project folder and run:
```bash
pip install -r requirements.txt
```

This installs:
- **FastAPI** - Web framework to create the API
- **Uvicorn** - Server to run the application
- **Sentence-Transformers** - AI model for understanding text
- **NumPy** - For mathematical calculations
- **Pydantic** - For data validation
- **Pytest** - For running tests

### Step 4: Set Up Environment Variables
1. Copy `.env.example` to create a new file called `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file and change the API token:
   ```
   API_TOKEN=your-secure-token-here
   EMBEDDING_DIM=512
   ```

### Step 5: Run the Application
Start the server with:
```bash
uvicorn app.main:app --reload
```

The API will be available at: `http://localhost:8000`

##  How to Use the API

### 1. Add a Patient Note

**Endpoint:** `POST /add_note`

**What it does:** Saves a medical note for a patient

**How to use:**
```bash
curl -X POST http://localhost:8000/add_note \
  -H "Content-Type: application/json" \
  -H "x-api-token: your-secure-token-here" \
  -d '{"patient_id": "P001", "note": "Patient has fever and cough"}'
```

**Response:**
```json
{"status": "ok"}
```

### 2. Search for Notes

**Endpoint:** `GET /search_notes?q=your-search-query`

**What it does:** Finds the most relevant notes based on your search

**How to use:**
```bash
curl -X GET "http://localhost:8000/search_notes?q=cough" \
  -H "x-api-token: your-secure-token-here"
```

**Response:**
```json
{
  "query": "cough",
  "matches": [
    {
      "patient_id": "P001",
      "note": "Patient has fever and cough",
      "score": 0.95
    }
  ]
}
```

## 🔒 Security

The API uses token-based authentication. Every request must include an `x-api-token` header with your secret token. Without a valid token, requests will be rejected with a 401 error.

## 🧪 Running Tests

To verify everything is working correctly, run:
```bash
pytest app/tests/
```

This will test:
- Adding notes to the system
- Searching for notes
- API authentication

##  How It Works

### Semantic Search Explained Simply

1. **When you add a note:** The system converts the text into a list of numbers (called a "vector" or "embedding") using an AI model. These numbers capture the meaning of the text.

2. **When you search:** Your search query is also converted into numbers using the same AI model.

3. **Finding matches:** The system compares the numbers from your search with the numbers from all stored notes. Notes with similar numbers have similar meanings, so they get higher scores.

4. **Results:** The top 3 most relevant notes are returned, ranked by their similarity score (0 to 1, where 1 is most similar).

### Key Components

- **Embedding Model:** Uses `paraphrase-MiniLM-L3-v2` from Sentence Transformers - a lightweight AI model that understands text meaning
- **Storage:** Notes are stored in memory (RAM) - fast but data is lost when the server restarts
- **Search Algorithm:** Uses cosine similarity to find the most similar notes

## Configuration

Edit the `.env` file to customize:

- `API_TOKEN` - Your secret authentication token
- `EMBEDDING_DIM` - Dimension of embedding vectors (default: 512)

## API Documentation

Once the server is running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

These provide interactive documentation where you can test the API directly in your browser.

##  Technical Details

### Dependencies
- **FastAPI** - Modern, fast web framework for building APIs
- **Uvicorn** - Lightning-fast ASGI server
- **Sentence-Transformers** - State-of-the-art text embeddings
- **NumPy** - Efficient numerical operations
- **Pydantic** - Data validation using Python type hints
- **Pytest** - Testing framework



##  Future Enhancements

Potential improvements:
- Implement user management and role-based access
- Add pagination for search results
- Support for batch adding multiple notes
- Add filtering by date, patient ID, or other criteria
- Implement vector database (e.g., Pinecone, Weaviate) for better performance


