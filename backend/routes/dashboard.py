from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database.db import get_db, Student, AttendanceRecord
from datetime import date, timedelta

router = APIRouter()

@router.get("/summary")
async def get_summary(class_id: str, db: Session = Depends(get_db)):
    total = db.query(Student).filter(Student.class_id == class_id).count()
    today_records = db.query(AttendanceRecord).filter(
        AttendanceRecord.class_id == class_id,
        AttendanceRecord.date == date.today()
    ).all()
    present_today = sum(1 for r in today_records if r.present)
    return {
        "total_students": total,
        "present_today": present_today,
        "absent_today": total - present_today,
        "attendance_percent": round((present_today / total * 100) if total else 0, 1)
    }

@router.get("/trends")
async def get_trends(class_id: str, days: int = 30, db: Session = Depends(get_db)):
    start = date.today() - timedelta(days=days)
    records = db.query(AttendanceRecord).filter(
        AttendanceRecord.class_id == class_id,
        AttendanceRecord.date >= start
    ).all()
    total_students = db.query(Student).filter(Student.class_id == class_id).count()

    by_date = {}
    for r in records:
        d = str(r.date)
        if d not in by_date:
            by_date[d] = {"present": 0, "total": total_students}
        if r.present:
            by_date[d]["present"] += 1

    return [
        {"date": d, "percent": round(v["present"] / v["total"] * 100, 1) if v["total"] else 0}
        for d, v in sorted(by_date.items())
    ]
