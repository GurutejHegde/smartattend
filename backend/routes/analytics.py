from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db, Student, AttendanceRecord
from itertools import groupby

router = APIRouter()

def compute_risk(records):
    if not records:
        return "UNKNOWN"
    total = len(records)
    present = sum(1 for r in records if r.present)
    pct = present / total * 100

    # Streak detection
    sorted_records = sorted(records, key=lambda r: r.date, reverse=True)
    streak = 0
    for r in sorted_records:
        if not r.present:
            streak += 1
        else:
            break

    if streak >= 3 or pct < 60:
        return "CRITICAL"
    elif pct < 75:
        return "HIGH"
    elif pct < 85:
        return "MEDIUM"
    return "LOW"

@router.get("/at-risk")
async def get_at_risk_students(class_id: str, db: Session = Depends(get_db)):
    students = db.query(Student).filter(Student.class_id == class_id).all()
    at_risk = []
    for s in students:
        records = db.query(AttendanceRecord).filter(
            AttendanceRecord.student_id == s.id
        ).all()
        risk = compute_risk(records)
        total = len(records)
        present = sum(1 for r in records if r.present)
        pct = round(present / total * 100, 1) if total else 0
        if risk in ("HIGH", "CRITICAL"):
            at_risk.append({
                "name": s.name, "usn": s.usn,
                "attendance_percent": pct, "risk": risk
            })
    return sorted(at_risk, key=lambda x: x["attendance_percent"])

@router.get("/student/{usn}")
async def get_student_analytics(usn: str, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.usn == usn).first()
    if not student:
        return {"error": "Student not found"}
    records = db.query(AttendanceRecord).filter(
        AttendanceRecord.student_id == student.id
    ).order_by(AttendanceRecord.date).all()
    total = len(records)
    present = sum(1 for r in records if r.present)
    return {
        "name": student.name, "usn": student.usn,
        "total_classes": total,
        "attended": present,
        "attendance_percent": round(present / total * 100, 1) if total else 0,
        "risk_level": compute_risk(records),
        "history": [{"date": str(r.date), "present": r.present} for r in records]
    }
