from sqlalchemy import create_engine, Column, Integer, String, Float, Date, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./smartattend.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    usn = Column(String, unique=True, index=True, nullable=False)
    class_id = Column(String, nullable=False)
    face_encoding = Column(Text)   # JSON array of 128 floats
    photo_path = Column(String)

class AttendanceRecord(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, nullable=False)
    class_id = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    present = Column(Boolean, default=False)

class ClassSession(Base):
    __tablename__ = "classes"
    id = Column(Integer, primary_key=True)
    class_id = Column(String, unique=True)
    name = Column(String)
    subject = Column(String)
    teacher_name = Column(String)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine)
