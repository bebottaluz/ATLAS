# ATLAS — Intelligent Personal Assistant

[![ATLAS CI](https://github.com/bebottaluz/ATLAS/actions/workflows/ci.yml/badge.svg)](https://github.com/bebottaluz/ATLAS/actions/workflows/ci.yml)

## Overview

ATLAS is a personal assistant project built with Python
and FastAPI, designed to evolve into an intelligent
desktop assistant with voice recognition, artificial
intelligence, and task automation.

The project follows a modular backend architecture,
separating API routes, business logic, and automated tests.

## Current Features

- REST API built with FastAPI
- Modular routing architecture
- Command processing and validation
- Local date and time retrieval
- Health check endpoint
- Unit and integration tests
- Code coverage support
- Interactive API documentation

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX
- Git and GitHub

## Project Structure

```text
ATLAS/
├── routers/
│   ├── __init__.py
│   ├── home.py
│   ├── health.py
│   └── commands.py
├── services/
│   ├── __init__.py
│   └── command_service.py
├── tests/
│   ├── __init__.py
│   ├── test_command_service.py
│   └── test_api.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/bebottaluz/ATLAS.git
cd ATLAS
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python -m uvicorn main:app --reload
```

API: http://127.0.0.1:8000

Interactive documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API welcome message |
| GET | /health | Health check |
| POST | /commands | Process user commands |

### Request Example

```json
{
  "command": "Que horas são?"
}
```

### Response Example

```json
{
  "status": "success",
  "command": "Que horas são?",
  "response": "Agora são 18:30."
}
```

## Running Tests

```bash
python -m pytest -v
```

## Code Coverage

```bash
python -m pytest --cov=services --cov=routers --cov=main --cov-report=term-missing
```

## Roadmap

- [ ] Continuous integration with GitHub Actions
- [ ] Artificial intelligence integration
- [ ] Database integration
- [ ] Conversation history
- [ ] Persistent memory
- [ ] External API integrations
- [ ] Internet search
- [ ] Application automation
- [ ] Speech recognition
- [ ] Text-to-speech
- [ ] Desktop graphical interface
- [ ] Wake word detection

## Project Status

Under active development.