# Task Manager with AI Integration

**Tech Stack:** React.js, FastAPI, OpenAI API, AWS, CI/CD (GitHub Actions)

## Overview
A full-stack task manager with AI-assisted task prioritization.  
Demonstrates modern engineering practices and AI integration for productivity apps.

## Features
- Built frontend in React.js and backend APIs with FastAPI integrated to OpenAI API.
- Implemented CI/CD pipeline (GitHub Actions) and deployed services on AWS.
- Demonstrated full-stack engineering with AI agent workflows.

## Getting Started

### Backend (FastAPI)
1. Install dependencies:
```bash
pip install -r requirements.txt
```
2. Run API server:
```bash
uvicorn backend:app --reload
```

### Frontend (React.js)
```bash
cd frontend
npm install
npm start
```

## Deployment
- AWS EC2 / ECS for backend, S3 + CloudFront for frontend.
- GitHub Actions workflow for CI/CD included.

## License
MIT
