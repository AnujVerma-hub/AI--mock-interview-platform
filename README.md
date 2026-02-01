# AI--mock-interview-platform

An AI-powered mock interview platform that conducts role-specfic interviews, generates dynamic questions using LLMs (Ollama), evaluate candidate answers, and provides
structured feedback - all in real time.

The system is robust, demo-safe, and fully offline-capable using a locally hosted LLM.


## Key Features:
- Resume-based Questioning - Questions adapt to resume & JD skills
- Dynamic Question Generation - Each question generated live by AI
- Scores on accuracy, clarity, and depth.
- Prevents crashes from malformed LLM output.


## Tech Stack:
- Backend: FastAPI, Python
- LLM: Ollama
- HTTP client: Requests
- State Management: In-memory

## Setup Instructions:

### Install Dependencies
```
Bash
pip install fastapi uvicorn requests
```
### Install & Run Ollama
```
Bash
ollama pull "your ollama model"
```

### Start Backend Server
```
Bash
uvicorn main:app --reload

```
