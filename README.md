# Daily OS Growth - Reflection API

A FastAPI-based backend application for tracking daily growth through morning reflections, evening reviews, skills development, and user management.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Tech Stack](#tech-stack)
3. [Project Structure](#project-structure)
4. [Setup Instructions](#setup-instructions)
5. [Running the Application](#running-the-application)
6. [Environment Configuration](#environment-configuration)
7. [Docker Deployment](#docker-deployment)
8. [Verify Application](#verify-application)

---

## 🎯 Project Overview

**Daily OS Growth** is a reflection and personal growth tracking application that helps users:
- Track morning activities, priorities, and confidence levels
- Log evening wins, mistakes, lessons learned, and mood
- Manage skills and practice activities
- Monitor progress with ratings and metrics

This backend provides REST API endpoints to manage users, reflections, activities, and skills.

---

## 🛠️ Tech Stack

- **Framework**: FastAPI (Python web framework)
- **Database**: PostgreSQL (with async support via asyncpg)
- **ORM**: SQLAlchemy 2.0 (async-compatible)
- **Server**: Uvicorn (ASGI server)
- **Containerization**: Docker & Docker Compose
- **Environment Management**: python-dotenv

### Dependencies
```
fastapi==0.111.0
uvicorn[standard]==0.23.2
SQLAlchemy==2.0.21
asyncpg==0.28.0
python-dotenv==1.0.0
pydantic==1.10.13
```

---

## 📁 Project Structure

```
DailyOsGrowth/
├── docker-compose.yml          # Docker orchestration file
├── Dockerfile                   # Docker build configuration
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (not in repo)
│
└── app/
    ├── __init__.py             # Package initialization
    ├── main.py                 # FastAPI application entry point
    ├── config.py               # Configuration & settings
    ├── database.py             # Database connection & initialization
    ├── models.py               # SQLAlchemy ORM models
    ├── schemas.py              # Pydantic request/response schemas
    ├── crud.py                 # Create, Read, Update, Delete operations
    │
    └── routers/
        ├── __init__.py
        ├── users.py            # User management endpoints
        ├── mornings.py         # Morning reflection endpoints (template)
        ├── evenings.py         # Evening reflection endpoints (template)
        └── skills.py           # Skills tracking endpoints (template)
```

---

## 📦 Setup Instructions

### Prerequisites
- Python 3.11+
- Docker & Docker Compose (for containerized setup)
- PostgreSQL (local setup) or use Docker

### Step 1: Clone/Setup the Project
```bash
# Navigate to project directory
cd DailyOsGrowth
```

### Step 2: Create Environment File
Create a `.env` file in the root directory:

```env
# Local Database Setup
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/daily_os_growth

# Docker Setup
DOCKER_DATABASE_URL=postgresql+asyncpg://user:password@db:5432/daily_os_growth
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=daily_os_growth
```

### Step 3: Install Dependencies (Local Setup)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Step 4: Initialize Database
```bash
# Automatic initialization happens on app startup
# OR manually run in Python:
# python -c "import asyncio; from app.database import init_models; asyncio.run(init_models())"
```

---

## 🚀 Running the Application

### Option 1: Local Development
```bash
# Ensure PostgreSQL is running
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Run the FastAPI server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Option 2: Docker Compose (Recommended)
```bash
# Build and start services
docker-compose up --build

# Services start on:
# - API: http://localhost:8000
# - Database: localhost:5432
# - API Docs: http://localhost:8000/docs
```

### Verify Application is Running
- **API Health**: http://localhost:8000/ → Returns `{"msg": "Reflection API is running "}`
- **Interactive Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc


**Environment Variables:**
- `DATABASE_URL`: PostgreSQL connection string (local development)
- `DOCKER_DATABASE_URL`: PostgreSQL connection string (Docker environment)
- `POSTGRES_USER`: PostgreSQL username
- `POSTGRES_PASSWORD`: PostgreSQL password
- `POSTGRES_DB`: Database name

---

## 🐳 Docker Deployment

### Dockerfile Breakdown

```dockerfile
FROM python:3.11-slim              # Lightweight Python 3.11 image
WORKDIR /app                       # Set working directory
COPY requirements.txt .            # Copy dependencies
RUN pip install -r requirements.txt # Install packages
COPY . .                           # Copy application code
CMD ["uvicorn", ...]               # Run FastAPI server
```

### Docker Compose Breakdown

**Services:**

1. **Database (db)**
   - PostgreSQL 15
   - Container name: `reflection_postgres`
   - Port: 5432
   - Volume: `postgres_data` (persistent storage)

2. **Backend (backend)**
   - FastAPI application
   - Container name: `reflection_backend`
   - Port: 8000
   - Depends on: `db` service
   - Hot reload: Enabled via volumes

### Docker Commands

```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down

# Remove volumes (WARNING: deletes data)
docker-compose down -v

# Rebuild images
docker-compose up --build
```

---

## ✅ Verify Application is Running

- **API Health**: http://localhost:8000/ → Returns `{"msg": "Reflection API is running "}`
- **Interactive Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc

---

## 🔒 Security & Best Practices

- **Passwords**: Ensure proper hashing before production
- **Validation**: Pydantic validates all inputs
- **Environment**: Keep `.env` file secure and out of version control
- **Database**: Async queries prevent blocking operations

---

## 📚 Useful Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Async](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
