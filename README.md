# Local AI-Powered CRUD API

## Project Overview

This project is a Local AI-Powered CRUD API developed using FastAPI, SQLite, and Ollama. It allows users to manage student records through CRUD operations and interact with a locally running AI model.

The project uses the Llama 3.2 model through Ollama to generate AI responses. It also stores AI questions and answers in an SQLite database.

## Technologies Used

- Python
- FastAPI
- SQLite
- Ollama
- Llama 3.2
- Uvicorn
- Linux (Ubuntu)
- Systemd

## Features

### 1. Student Management (CRUD Operations)

- Create new student records.
- View all student records.
- View a particular student by ID.
- Update existing student details.
- Delete student records.

### 2. Local AI Integration

- Accept questions through the `/ai/ask` endpoint.
- Generate responses using the locally installed Llama 3.2 model.
- Save AI questions and answers in the database.
- View previous AI interactions through `/ai/history`.

### 3. Systemd Service

The application runs as a Linux systemd service named `new.service`. It is configured to restart automatically if the application stops unexpectedly.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/students` | Create a student |
| GET | `/students` | View all students |
| GET | `/students/{student_id}` | View a student by ID |
| PUT | `/students/{student_id}` | Update student details |
| DELETE | `/students/{student_id}` | Delete a student |
| POST | `/ai/ask` | Ask the local AI model |
| GET | `/ai/history` | View AI question history |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/local-ai-api.git
cd local-ai-api
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and prepare Ollama

Install Ollama, then download the model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running.

### 5. Run the FastAPI application

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Open the API documentation in your browser:

`http://localhost:8000/docs`

## Project Structure

```text
local-ai-api/
│
├── main.py
├── requirements.txt
├── new.service
├── README.md
├── .gitignore
└── screenshots/
```

The SQLite database is created locally by the application and is excluded from GitHub.

## Screenshots

The `screenshots` folder contains evidence of:

- Ollama AI response
- CRUD API endpoints
- Successful AI question and answer
- AI history records
- Systemd automatic restart
- Application service logs

## Conclusion

This project demonstrates how FastAPI, SQLite, and a locally hosted AI model can be combined to build an API application. It also provides practical experience with REST API development, database operations, AI integration, Linux services, and automatic application recovery.
