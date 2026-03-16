# 📚 AI Course Generator Agent

A powerful multi-agent AI system that generates personalized learning courses using LangGraph, FastAPI, and Streamlit.

## ✨ Features

- **Multi-Agent Architecture**: 5 specialized AI agents working together
  - 🎯 Goal Analyzer - Extracts learning objectives
  - 📋 Prerequisite Agent - Identifies required background knowledge
  - 📚 Resource Agent - Curates best learning materials
  - 📅 Planner Agent - Creates structured day-by-day roadmap
  - 📖 Lesson Agent - Generates comprehensive lesson content

- **Modern Tech Stack**
  - FastAPI backend for high-performance API
  - Streamlit for interactive UI
  - LangGraph for agentic workflow orchestration
  - **Google Gemini AI** for course generation (or OpenAI GPT)
  - Docker for containerized deployment
  - Poetry for dependency management

- **Production Ready**
  - Health check endpoints
  - Error handling
  - Configurable environment variables
  - Containerized with Docker Compose

## 🏗️ Architecture

```
User (Streamlit)
       │
       ▼
FastAPI Backend
       │
       ▼
LangGraph Agent Workflow
       │
 ┌───────────────┬──────────────┬─────────────┐
 ▼               ▼              ▼             ▼
Goal Agent   Prerequisite   Resource      Planner
               Agent         Agent         Agent
                                 │
                                 ▼
                           Lesson Generator
                                 │
                                 ▼
                          Course Output
```

## 📁 Project Structure

```
ai-course-generator/
├── backend/
│   └── app/
│       ├── main.py              # FastAPI application
│       ├── graph.py             # LangGraph workflow
│       ├── agents/
│       │   ├── goal_agent.py
│       │   ├── prereq_agent.py
│       │   ├── resource_agent.py
│       │   ├── planner_agent.py
│       │   └── lesson_agent.py
│       ├── schemas/
│       │   └── course_schema.py
│       └── services/
│           └── llm_service.py
├── frontend/
│   └── streamlit_app.py
├── docker/
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose (optional)
- **Google Gemini API key** (or OpenAI API key if you prefer)

### Method 1: Local Development (Without Docker)

#### 1. Install Dependencies

Using pip:
```bash
pip install -r requirements.txt
```

Using Poetry (recommended):
```bash
poetry install
```

#### 2. Set Environment Variables

Create a `.env` file in the root directory:
```bash
cp .env.example .env
```

Edit `.env` and add your **Google Gemini API key**:
```
GOOGLE_API_KEY=your-google-api-key-here
```

📝 **Get your API key from:** https://makersuite.google.com/app/apikey

See [GEMINI_SETUP.md](GEMINI_SETUP.md) for detailed setup instructions.

#### 3. Run the Backend

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
Swagger docs at `http://localhost:8000/docs`

#### 4. Run the Frontend

In a new terminal:
```bash
streamlit run frontend/streamlit_app.py
```

The UI will be available at `http://localhost:8501`

### Method 2: Docker Deployment

#### 1. Build and Run with Docker Compose

```bash
cd docker
docker-compose up --build
```

This will start both backend and frontend services.

#### 2. Access the Application

- Frontend (Streamlit): http://localhost:8501
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 💡 Usage

1. Open the Streamlit app at `http://localhost:8501`
2. Enter your learning goal, e.g., "Teach me Machine Learning in 30 days"
3. Click "Generate Course 🚀"
4. Wait for the AI agents to generate your personalized course
5. Explore the generated content across different tabs:
   - 🎯 Learning Goal
   - 📋 Prerequisites
   - 📚 Resources
   - 📅 Roadmap & Lessons

## 🔧 Configuration

### Using Different LLM Providers

#### Google Gemini (Default)
```python
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.3
)
```

**Get API Key:** https://makersuite.google.com/app/apikey  
**Setup Guide:** See [GEMINI_SETUP.md](GEMINI_SETUP.md)

#### OpenAI (Alternative)
```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)
```

#### Groq (Alternative)
```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="mixtral-8x7b-32768",
    temperature=0.3
)
```

Update the `.env` file accordingly:
```
# For Gemini (default)
GOOGLE_API_KEY=your_api_key_here

# For OpenAI
OPENAI_API_KEY=your_api_key_here

# For Groq
GROQ_API_KEY=your_api_key_here
```

## 🧪 Testing the API

### Using curl

```bash
curl -X POST "http://localhost:8000/generate-course" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Teach me Python in 30 days"}'
```

### Using Python requests

```python
import requests

response = requests.post(
    "http://localhost:8000/generate-course",
    json={"prompt": "Teach me Python in 30 days"}
)

print(response.json())
```

## 🛠️ Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black .
isort .
```

### Adding New Agents

1. Create a new agent file in `backend/app/agents/`
2. Define the agent function following the pattern:
   ```python
   def new_agent(state):
       # Process state
       # Return updated state
       return {"new_field": result}
   ```
3. Add the agent to the graph in `graph.py`

## 📝 Example Output

When you input: "Teach me Machine Learning in 30 days"

The system generates:

### Prerequisites
- Linear Algebra
- Probability & Statistics
- Python Programming
- Calculus basics

### Resources
- Coursera: Machine Learning by Andrew Ng
- Book: "Hands-On Machine Learning"
- YouTube: StatQuest Channel
- Kaggle for practice

### Roadmap
**Week 1: Foundations**
- Day 1: Introduction to ML
- Day 2: Linear Algebra Review
- Day 3: Probability Basics
- ...

### Lessons
Detailed explanations, examples, and exercises for each day.

## 🎯 Why This Project?

This project demonstrates:

✅ **Agentic AI** - Multiple autonomous AI agents  
✅ **LangGraph** - Production-grade workflow orchestration  
✅ **FastAPI** - Modern, high-performance backend  
✅ **Streamlit** - Interactive data applications  
✅ **Docker** - Containerized microservices  
✅ **Poetry** - Professional dependency management  

Perfect for showcasing AI engineering skills to potential employers or clients!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - feel free to use this project for learning or commercial purposes.

## 🙏 Acknowledgments

- LangChain team for LangGraph
- FastAPI team for the amazing framework
- Streamlit team for the UI library
- OpenAI for providing the GPT models

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Check the API documentation at `/docs`
- Review the example outputs in this README

---

Made with ❤️ by AI Course Generator Team
