---
title: YouTube RAG Agent (Groq Edition)
emoji: "🎥"
colorFrom: blue
colorTo: pink
sdk: docker
app_port: 7860
pinned: false
---

# YouTube RAG Agent (Groq Edition)

A Streamlit-based chatbot that processes YouTube video transcripts and answers questions about them using Retrieval-Augmented Generation (RAG) powered by Groq LLM.

## Features

- 🎥 Extract transcripts from YouTube videos
- 🔍 Vector embeddings with FAISS for semantic search
- 💬 RAG-powered chat interface for video analysis
- ⚡ Fast inference using Groq API (llama-3.3-70b-versatile)
- 🎨 Clean Streamlit UI

## Prerequisites

- Python 3.8+
- Groq API key (get one at https://console.groq.com)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd YOUTUBE-RAG-AGENT
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your Groq API key
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

1. Enter a YouTube video URL in the sidebar
2. Click "Process Video" to extract and embed the transcript
3. Ask questions about the video in the chat interface

## Project Structure

```
YOUTUBE-RAG-AGENT/
├── app.py                 # Main Streamlit application
├── inspect_yt.py         # YouTube inspection utilities
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── README.md            # This file
└── src/
    ├── ingest.py        # YouTube transcript extraction
    ├── rag.py           # RAG chain implementation
    └── vector_store.py  # FAISS vector store management
```

## Configuration

You can customize the Groq model by setting the `GROQ_MODEL` environment variable:

```bash
GROQ_API_KEY=your_key
GROQ_MODEL=llama-3.3-70b-versatile  # Change model as needed
```

## Dependencies

- **streamlit**: Web UI framework
- **langchain**: LLM orchestration
- **langchain-groq**: Groq integration
- **youtube-transcript-api**: YouTube transcript extraction
- **faiss-cpu**: Vector similarity search
- **sentence-transformers**: Embeddings
- **python-dotenv**: Environment variable management

## Deployment

### Deploy to Streamlit Cloud 🚀

The easiest way to deploy this app is using Streamlit Cloud:

1. **Push to GitHub** - Make sure your code is in a GitHub repository
2. **Go to** [share.streamlit.io](https://share.streamlit.io/)
3. **Click "New app"** and select your repository
4. **Add secrets** in the Advanced settings:
   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   GROQ_MODEL = "llama-3.3-70b-versatile"
   ```
5. **Deploy!** - Your app will be live in minutes

📖 **Detailed deployment guide:** See [DEPLOYMENT.md](DEPLOYMENT.md) for complete instructions

### Local Deployment

For local development, use the `.env` file:
```bash
# .env (not committed to git)
GROQ_API_KEY=your_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

The app automatically detects whether it's running locally or on Streamlit Cloud!

## License

MIT

## Security Notes

- Never commit `.env` file with actual API keys
- Use `.env.example` as a template for required variables
- Keep your Groq API key confidential
