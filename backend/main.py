from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import students, attendance, dashboard, analytics
from database.db import init_db

app = FastAPI(title="SmartAttend API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router, prefix="/api/students", tags=["Students"])
app.include_router(attendance.router, prefix="/api/attendance", tags=["Attendance"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def root():
    return {"message": "SmartAttend API Running"}
