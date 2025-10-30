# AI Chatbot - Django & Groq

## Overview
A modern, agentic AI chatbot application built with Django and powered by Groq's fast AI inference. This chatbot features a clean, responsive web interface with real-time messaging capabilities and conversation history management.

## Purpose
This application provides an interactive AI assistant that can help users with:
- Answering questions
- Providing explanations and information
- Brainstorming ideas
- Having engaging conversations
- General knowledge assistance

## Recent Changes (October 29, 2025)
- Initial project setup with Django 5.2.7
- Integrated Groq API for LLM inference using llama-3.3-70b-versatile model
- Built modern chat UI with Tailwind CSS featuring:
  - Animated message bubbles
  - Typing indicators
  - Responsive design
  - Gradient backgrounds
- Implemented session-based conversation history
- Added conversation clearing functionality
- Configured Django server workflow on port 5000

## Project Architecture

### Technology Stack
- **Backend Framework**: Django 5.2.7
- **AI/LLM Provider**: Groq API (llama-3.3-70b-versatile)
- **Frontend**: Django Templates + Vanilla JavaScript + Tailwind CSS
- **Session Management**: Django sessions (SQLite-backed)
- **Python Version**: 3.11

### File Structure
```
.
├── chatbot_project/          # Main Django project
│   ├── settings.py          # Configuration with Groq API setup
│   ├── urls.py              # Root URL routing
│   └── wsgi.py              # WSGI configuration
├── chat/                     # Chat application
│   ├── views.py             # Chat logic and API endpoints
│   ├── urls.py              # Chat URL routing
│   └── templates/chat/      # HTML templates
│       └── index.html       # Main chat interface
├── manage.py                 # Django management script
└── db.sqlite3               # SQLite database
```

### Key Features
1. **Conversation Management**: Session-based history maintains context across messages
2. **Real-time Chat**: Asynchronous messaging with typing indicators
3. **Modern UI**: Gradient designs, smooth animations, and responsive layout
4. **Error Handling**: Graceful error messages for API failures
5. **Conversation Reset**: Clear chat history to start fresh

## User Preferences
- Using Groq API for fast, high-quality AI responses
- Modern, visually appealing UI with animations
- Simple, intuitive user experience

## Environment Variables
- `GROQ_API_KEY`: Groq API key for authentication (stored in Replit Secrets)
- `SECRET_KEY`: Django secret key for session management

## How to Use
1. The application runs automatically via the Django Server workflow
2. Access the chat interface at the root URL
3. Type messages in the input field and press Send or Enter
4. The AI assistant will respond with helpful information
5. Use "Clear Chat" to reset the conversation history

## Development Notes
- Server runs on `0.0.0.0:5000` for Replit compatibility
- Uses session storage for conversation history (in-memory, per session)
- No persistent database storage for messages (sessions only)
- Development server configured with DEBUG=True
