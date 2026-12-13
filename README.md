# Generative AI & LLM APIs – AI Chatbot

## Project Description
This project is an AI-powered chatbot developed using Python, FastAPI, and Google Gemini API. It allows users to interact with an AI assistant through a simple web interface.

## Technologies Used
- Python
- FastAPI
- Google Gemini API
- HTML
- CSS
- JavaScript
- Python-dotenv

## Features
- AI-powered conversations
- Gemini API integration
- User and assistant roles
- Conversation history
- Error handling
- Automatic retry for temporary API errors
- Simple chatbot interface

## Project Structure
```text
Day-13_Generative_AI_Chatbot/
├── main.py
├── database.py
├── chat.html
├── .env
├── .gitignore
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## API Configuration
Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key
```

Never upload your `.env` file to GitHub.

## Result
Successfully developed and tested an AI chatbot using Generative AI and Gemini API.