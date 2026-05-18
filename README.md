# SmartAttend — AI-Powered Campus Attendance System

## Quick Start

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# API docs at http://localhost:8000/docs
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# App at http://localhost:5173
```

## Risk Logic
- HIGH RISK: attendance < 75%
- CRITICAL: absent 3+ consecutive classes

## Anti-Spoofing
Image hash comparison detects duplicate/reused photo uploads.
