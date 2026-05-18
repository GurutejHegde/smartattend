from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db, Student
from ai.face_engine import extract_face_encoding
import shutil, os, json

router = APIRouter()
UPLOAD_DIR = "./uploads"

@router.post("/register")
async def register_student(
    name: str = Form(...),
    usn: str = Form(...),
    class_id: str = Form(...),
    photo: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Save photo
    photo_path = f"{UPLOAD_DIR}/students/{usn}.jpg"
    os.makedirs(os.path.dirname(photo_path), exist_ok=True)
    with open(photo_path, "wb") as f:
        shutil.copyfileobj(photo.file, f)

    # Extract face encoding
    encoding = extract_face_encoding(photo_path)
    if encoding is None:
        raise HTTPException(status_code=400, detail="No face detected in photo")

    # Save to DB
    student = Student(
        name=name, usn=usn, class_id=class_id,
        face_encoding=json.dumps(encoding), photo_path=photo_path
    )
    db.add(student)
    db.commit()
    return {"message": f"Student {name} registered successfully", "usn": usn}

@router.get("/")
async def list_students(class_id: str = None, db: Session = Depends(get_db)):
    query = db.query(Student)
    if class_id:
        query = query.filter(Student.class_id == class_id)
    return query.all()
