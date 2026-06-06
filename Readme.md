# RAG AI Knowledge Retrieval System

A Retrieval-Augmented Generation (RAG) system that enables users to query information from their own video content. The pipeline converts videos into searchable knowledge, generates vector embeddings, retrieves relevant context, and produces responses using a Large Language Model (LLM).

---

# Workflow

```text
Videos
   ↓
Audio Extraction
   ↓
Speech-to-Text
   ↓
Vector Embeddings
   ↓
Semantic Search
   ↓
LLM Response Generation
```

---

# Step 1: Add Video Files

Place all video files inside the `videos/` directory.

Example:

```text
videos/
├── video1.mp4
├── video2.mp4
└── video3.mp4
```

---

# Step 2: Extract Audio

Convert video files into MP3 audio files.

Run:

```bash
python video-mp3.py
```

Output:

```text
audio/
├── video1.mp3
├── video2.mp3
└── video3.mp3
```

---

# Step 3: Generate Transcripts

Convert audio files into structured JSON transcripts.

Run:

```bash
python mp3-json.py
```

Output:

```text
json/
├── video1.json
├── video2.json
└── video3.json
```

---

# Step 4: Create Vector Embeddings

Generate embeddings from transcript data and build a searchable vector database.

Run:

```bash
python json-vectors.py
```

This process:

* Reads transcript files
* Preprocesses text
* Generates embeddings
* Stores text and vectors in a DataFrame
* Saves the result as a Joblib file

Output:

```text
knowledge_base.joblib
```

---

# Step 5: Query the Knowledge Base

Load the vector database and perform retrieval-based question answering.

Run:

```bash
python incoming_request.py
```

Workflow:

1. Receive a user query
2. Generate a query embedding
3. Perform similarity search
4. Retrieve relevant context
5. Construct an LLM prompt
6. Generate a response

---

# Project Structure

```text
project/
│
├── videos/
├── audio/
├── json/
│
├── video-mp3.py
├── mp3-json.py
├── json-vectors.py
├── incoming_request.py
│
├── knowledge_base.joblib
├── requirements.txt
└── README.md
```

---

# Technologies

* Python
* Ollama
* BGE-M3 Embeddings
* Whisper
* NumPy
* Pandas
* Scikit-Learn
* Joblib

---

# Features

* Video Content Indexing
* Automatic Speech Transcription
* Vector-Based Semantic Search
* Retrieval-Augmented Generation (RAG)
* Local LLM Integration
* Context-Aware Responses
* Custom Knowledge Base Creation

---

# Future Enhancements

* PDF Support
* PowerPoint Support
* Hybrid Search (Keyword + Vector Search)
* Metadata Filtering
* Multi-Language Processing
* Web Interface
* Conversation History
* Streaming Responses

---

# Usage

After processing your content:

```bash
python incoming_request.py
```

Enter a query and the system will retrieve relevant information from the indexed content and generate a response using the configured LLM.
