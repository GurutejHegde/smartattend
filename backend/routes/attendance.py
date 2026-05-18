from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
from database.db import get_db, Student, AttendanceRecord
from ai.face_engine import detect_and_identify, is_duplicate_image
import shutil, os, json, hashlib
from datetime import date

router = APIRouter()
UPLOAD_DIR = "./uploads"
recent_hashes = []  # In-memory anti-spoofing store (use Redis in production)

@router.post("/mark")
async def mark_attendance(
    class_id: str = Form(...),
    session_date: str = Form(default=str(date.today())),
    classroom_photo: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Anti-spoofing: hash check
    contents = await classroom_photo.read()
    img_hash = hashlib.md5(contents).hexdigest()
    if is_duplicate_image(img_hash, recent_hashes):
        return {"warning": "Duplicate image detected — possible proxy attempt", "present": []}
    recent_hashes.append(img_hash)

    # Save classroom photo
    photo_path = f"{UPLOAD_DIR}/sessions/{class_id}_{session_date}.jpg"
    os.makedirs(os.path.dirname(photo_path), exist_ok=True)
    with open(photo_path, "wb") as f:
        f.write(contents)

    # Load all students for this class
    students = db.query(Student).filter(Student.class_id == class_id).all()
    known_encodings = [json.loads(s.face_encoding) for s in students if s.face_encoding]
    known_ids = [s.id for s in students if s.face_encoding]

    # Run face recognition
    present_ids = detect_and_identify(photo_path, known_encodings, known_ids)

    # Write attendance records
    for student in students:
        record = AttendanceRecord(
            student_id=student.id,
            class_id=class_id,
            date=date.fromisoformat(session_date),
            present=(student.id in present_ids)
        )
        db.add(record)
    db.commit()

    present_names = [s.name for s in students if s.id in present_ids]
    absent_names = [s.name for s in students if s.id not in present_ids]
    return {
        "date": session_date,
        "total": len(students),
        "present_count": len(present_ids),
        "present": present_names,
        "absent": absent_names
    }

@router.get("/history")
async def get_history(class_id: str, db: Session = Depends(get_db)):
    records = db.query(AttendanceRecord).filter(AttendanceRecord.class_id == class_id).all()
    return records
