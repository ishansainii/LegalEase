# LegalEase Web Application

LegalEase is an innovative software solution designed to simplify the complexity of legal documents. With its advanced algorithms, it effortlessly processes legal documents in PDF or text format and delivers concise and easy-to-understand summaries.

## Architecture

The project has been refactored for production readiness with a modular architecture:

- **Flask Application (`app/`)**: Handles the core logic, web routes, and file processing.
  - **Routes (`app/routes.py`)**: Manages web endpoints.
  - **Models (`app/models.py`)**: Efficiently loads and manages ML models for summarization and translation.
  - **Utils (`app/utils.py`)**: Handles file parsing (PDF, DOCX, TXT).
- **Streamlit Chatbot (`GEMINI_chatbot/`)**: A separate service for the interactive AI chatbot.
- **Dockerized Services**: Both the main app and chatbot are containerized for easy deployment.

## Features

- **Document Summarization**: Upload legal documents (PDF, DOCX, TXT) and get instant summaries.
- **Multilingual Support**: Translate summaries into accessible languages (e.g., Hindi).
- **Audio Playback**: Convert text summaries to audio.
- **AI Chatbot**: Context-aware chatbot to answer questions about your documents (powered by Gemini).

## Prerequisites

- **Docker & Docker Compose** (Recommended for easiest setup)
- **Python 3.9+** (If running locally)

## Quick Start (Docker)

This is the recommended way to run the application as it handles all dependencies and services automatically.

1.  **Clone the repository**.
2.  **Configure Environment**:
    Copy `.env.example` to `.env` and fill in your API keys.
    ```bash
    cp .env.example .env
    # Edit .env and add your GOOGLE_API_KEY
    ```
3.  **Run with Docker Compose**:
    ```bash
    docker-compose up --build
    ```
4.  **Access the App**:
    - **Main Application**: [http://localhost:9000](http://localhost:9000)
    - **Chatbot**: [http://localhost:8501](http://localhost:8501)

## Running Locally (Development)

If you wish to run the services individually without Docker:

### 1. Main Flask Application

1.  **Create venv and install dependencies**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
2.  **Set Environment Variables**:
    ```bash
    export FLASK_APP=wsgi.py
    export MODEL_PATH=saved_model
    # Ensure you have the model or it will download automatically
    ```
3.  **Run the Server**:
    ```bash
    # Prod-like
    gunicorn --config gunicorn_config.py wsgi:app
    
    # Dev-mode
    python wsgi.py
    ```
    Access at http://localhost:9000

### 2. Streamlit Chatbot

1.  **Navigate to directory**:
    ```bash
    cd GEMINI_chatbot
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run Streamlit**:
    ```bash
    streamlit run chatbot.py
    ```
    Access at http://localhost:8501

## Structure

```
├── app/                 # Main Flask Application
│   ├── __init__.py      # App Factory
│   ├── routes.py        # Web Routes
│   ├── models.py        # ML Model Manager
│   ├── utils.py         # File Parsers
│   ├── static/          # CSS, JS, Images
│   └── templates/       # HTML Templates
├── GEMINI_chatbot/      # Chatbot Application
├── Dockerfile           # App Container Config
├── docker-compose.yml   # Orchestration
├── config.py            # App Utils
├── wsgi.py              # Entry Point
└── requirements.txt     # Dependencies
```
