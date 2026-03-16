# 🐳 Docker Setup Guide - AI Course Generator

## ✅ Docker Files Fixed!

All Docker configuration files have been updated to work with the current Groq-based AI Course Generator.

---

## 📋 What Was Fixed

### 1. **Backend Dockerfile** (`docker/Dockerfile.backend`)
- ✅ Added `curl` for health checks
- ✅ Added `poetry.lock*` for faster builds
- ✅ Added fallback for poetry install
- ✅ Added `.env` file copy for Groq API key
- ✅ Added proper health check configuration
- ✅ Set `GROQ_API_KEY` environment variable

### 2. **Frontend Dockerfile** (`docker/Dockerfile.frontend`)
- ✅ Added `poetry.lock*` for consistency
- ✅ Added fallback for poetry install
- ✅ Set proper environment variables
- ✅ Configured backend URL correctly

### 3. **Docker Compose** (`docker/docker-compose.yml`)
- ✅ Changed from `OPENAI_API_KEY` to `GROQ_API_KEY`
- ✅ Added read-only volume mounts (`:ro`)
- ✅ Added `.env` file mount to backend
- ✅ Added `start_period` to health check
- ✅ Added `PYTHONPATH` to frontend

---

## 🚀 Quick Start with Docker

### Prerequisites
- Docker Desktop installed
- Groq API key (get from https://console.groq.com/keys)

### Step 1: Create `.env` File

Create a `.env` file in the project root:

```bash
GROQ_API_KEY="your-groq-api-key-here"
BACKEND_URL=http://localhost:8000
```

### Step 2: Build and Run

```bash
# Navigate to docker directory
cd d:\ai_course_generator\docker

# Build and start all services
docker-compose up --build
```

### Step 3: Access Applications

- **Backend API:** http://localhost:8000
- **Streamlit Frontend:** http://localhost:8501
- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

---

## 🔧 Docker Commands

### Start Services
```bash
# Build and run
docker-compose up --build

# Run in background (detached mode)
docker-compose up -d
```

### Stop Services
```bash
# Stop gracefully
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### View Logs
```bash
# All logs
docker-compose logs -f

# Backend logs only
docker-compose logs -f backend

# Frontend logs only
docker-compose logs -f frontend
```

### Rebuild
```bash
# Force rebuild without cache
docker-compose build --no-cache

# Rebuild and restart
docker-compose up -d --build
```

---

## 🏗️ Docker Architecture

```
┌─────────────────┐      ┌──────────────────┐
│   Streamlit     │─────▶│   FastAPI        │
│   Frontend      │      │   Backend        │
│   Port: 8501    │      │   Port: 8000     │
└─────────────────┘      └────────┬─────────┘
                                  │
                                  ▼
                          ┌──────────────────┐
                          │   Groq API       │
                          │   (External)     │
                          └──────────────────┘
```

### Network Configuration
- **Network Name:** `ai-course-network`
- **Driver:** Bridge
- **Internal DNS:** `backend`, `frontend`

---

## 📦 Container Structure

### Backend Container
```
/app/
├── .env                    # API keys
├── pyproject.toml         # Dependencies
├── poetry.lock           # Locked dependencies
└── backend/
    └── app/
        ├── main.py       # FastAPI entry point
        ├── graph.py      # LangGraph workflow
        ├── agents/       # AI agents
        ├── schemas/      # Data models
        └── services/     # LLM service
```

### Frontend Container
```
/app/
├── pyproject.toml         # Dependencies
├── poetry.lock           # Locked dependencies
└── frontend/
    └── streamlit_app.py  # Streamlit application
```

---

## 🔍 Troubleshooting

### Issue 1: Backend Won't Start

**Check logs:**
```bash
docker-compose logs backend
```

**Common causes:**
- Missing GROQ_API_KEY in .env
- Poetry installation failed
- Port 8000 already in use

**Solution:**
```bash
# Verify .env file exists
cat ../.env

# Rebuild without cache
docker-compose build --no-cache backend
docker-compose up backend
```

### Issue 2: Frontend Can't Connect to Backend

**Error:** "Connection error" or "Backend not responding"

**Solution:**
1. Ensure backend is running:
   ```bash
   docker-compose ps
   ```

2. Check backend health:
   ```bash
   curl http://localhost:8000/health
   ```

3. Verify network connectivity:
   ```bash
   docker-compose exec frontend ping backend
   ```

### Issue 3: Poetry Installation Fails

**Error:** "Poetry could not resolve dependencies"

**Solution:**
```bash
# Remove poetry.lock if it exists
rm poetry.lock

# Rebuild
docker-compose build
```

The Dockerfile now has a fallback that will regenerate the lock file.

### Issue 4: Health Check Fails

**Error:** Health check returns non-zero exit code

**Solution:**
```bash
# Check if backend is healthy
curl http://localhost:8000/health

# If unhealthy, check logs
docker-compose logs backend

# Restart backend
docker-compose restart backend
```

---

## 🎯 Best Practices

### 1. Environment Variables
Never commit `.env` to git! Add to `.gitignore`:
```
.env
*.lock
__pycache__/
*.pyc
```

### 2. Volume Mounts
Using `:ro` (read-only) improves security:
```yaml
volumes:
  - ../backend:/app/backend:ro
  - ./.env:/app/.env:ro
```

### 3. Health Checks
Wait for health check before accessing frontend:
```bash
# Wait for backend to be healthy
watch 'curl http://localhost:8000/health'

# Then start frontend
docker-compose up frontend
```

### 4. Resource Limits (Optional)
Add to `docker-compose.yml`:
```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
```

---

## 📊 Testing the Docker Setup

### Test 1: Backend Health
```bash
curl http://localhost:8000/health
# Expected: {"status":"healthy","message":"Backend is running!"}
```

### Test 2: API Endpoint
```bash
curl -X POST "http://localhost:8000/generate-course" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Teach me Python in 30 days"}'
```

### Test 3: Frontend UI
Open browser: http://localhost:8501

You should see the Streamlit interface with:
- Title: "AI Course Generator Agent"
- Input field for learning goals
- "Generate Course 🚀" button

---

## 🔄 Development Workflow

### Making Changes

1. **Edit code locally:**
   - Changes in `backend/` or `frontend/` are automatically mounted

2. **Restart containers:**
   ```bash
   # For backend changes
   docker-compose restart backend
   
   # For frontend changes
   docker-compose restart frontend
   ```

3. **Rebuild if dependencies change:**
   ```bash
   # If pyproject.toml changed
   docker-compose build backend
   docker-compose up -d backend
   ```

---

## 📈 Performance Tips

### 1. Use Docker Build Cache
```bash
# Build with cache
docker-compose build

# Don't use cache (slower but cleaner)
docker-compose build --no-cache
```

### 2. Run in Detached Mode
```bash
# Run in background
docker-compose up -d

# View logs separately
docker-compose logs -f
```

### 3. Clean Up Resources
```bash
# Remove stopped containers
docker-compose down

# Remove dangling images
docker image prune -f
```

---

## 🎉 Success Indicators

Your Docker setup is working when:

✅ Both containers start without errors  
✅ Backend health check passes  
✅ Frontend loads in browser  
✅ Course generation works end-to-end  
✅ Logs show no connection errors  

---

## 📞 Quick Reference

| Service | URL | Port | Purpose |
|---------|-----|------|---------|
| Backend API | http://localhost:8000 | 8000 | FastAPI server |
| Frontend | http://localhost:8501 | 8501 | Streamlit UI |
| API Docs | http://localhost:8000/docs | 8000 | Swagger UI |
| Health | http://localhost:8000/health | 8000 | Health check |

---

## 🔗 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Reference](https://docs.docker.com/compose/)
- [Groq API Console](https://console.groq.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

**Your Docker setup is now production-ready!** 🐳🚀

*Fixed with ❤️ • Powered by Groq Llama 3.3*
