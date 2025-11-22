# 🎓 StudyXBuddies Backend

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![Groq](https://img.shields.io/badge/Groq-AI-orange?style=for-the-badge)](https://groq.com/)

> Backend API for StudyXBuddies - An AI-powered last-minute revision chatbot for students

## 🌟 Features

- ✨ Fast AI-powered responses using Groq's Llama 3.1 model
- 🚀 RESTful API built with FastAPI
- 🔒 CORS enabled for secure cross-origin requests
- 📝 Short, exam-focused answers
- 🎯 Contextual responses based on student queries

## 🛠️ Tech Stack

- **Framework:** FastAPI
- **AI Model:** Llama 3.1 8B (via Groq API)
- **Language:** Python 3.11+
- **Deployment:** Render

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- Groq API Key ([Get one here](https://console.groq.com))

### Setup

1. Clone the repository
```bash
git clone https://github.com/adityaisadkar/studyxbuddies-backend.git
cd studyxbuddies-backend
```

2. Create a virtual environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory
```env
GROQ_API_KEY=your_groq_api_key_here
```

5. Run the server
```bash
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

## 🔌 API Endpoints

### Root Endpoint
```http
GET /
```
Returns API information and available endpoints

**Response:**
```json
{
  "message": "StudyXBuddies API is running!",
  "endpoints": {
    "/chat": "POST - Send a question and get a response",
    "/health": "GET - Check API health"
  }
}
```

### Health Check
```http
GET /health
```
Returns the health status of the API

**Response:**
```json
{
  "status": "healthy",
  "service": "StudyXBuddies API"
}
```

### Chat Endpoint
```http
POST /chat
```
Send a question and receive an AI-generated answer

**Request Body:**
```json
{
  "message": "What is photosynthesis?",
  "username": "Aditya"
}
```

**Response:**
```json
{
  "response": "Photosynthesis is the process by which plants convert light energy into chemical energy...",
  "success": true
}
```

## 📖 API Documentation

Interactive API documentation is available at:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## 🚀 Deployment

### Deploy to Render

1. Push your code to GitHub
2. Create a new Web Service on [Render](https://render.com)
3. Connect your GitHub repository
4. Add environment variable:
   - Key: `GROQ_API_KEY`
   - Value: Your Groq API key
5. Deploy!

The service will be available at: `https://studyxbuddies-backend.onrender.com`

## 📁 Project Structure
```
studyxbuddies-backend/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── render.yaml         # Render deployment config
├── .env               # Environment variables (not in git)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🔐 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key | Yes |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Aditya Isadkar**
- GitHub: [@adityaisadkar](https://github.com/adityaisadkar)

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework for building APIs
- [Groq](https://groq.com/) - Ultra-fast AI inference
- [Render](https://render.com/) - Cloud deployment platform

---

Made with ❤️ for students preparing for exams
