import face_recognition
import numpy as np

def extract_face_encoding(image_path: str):
    """Extract 128-dim face encoding from a student registration photo."""
    image = face_recognition.load_image_file(image_path)
    encodings = face_recognition.face_encodings(image)
    if not encodings:
        return None
    return encodings[0].tolist()

def detect_and_identify(classroom_image_path: str, known_encodings: list, known_ids: list):
    """
    Detect all faces in a classroom image and match against known students.
    Returns list of matched student DB IDs.
    """
    classroom_image = face_recognition.load_image_file(classroom_image_path)
    face_locations = face_recognition.face_locations(classroom_image, model="hog")
    face_encodings = face_recognition.face_encodings(classroom_image, face_locations)

    known_np = [np.array(enc) for enc in known_encodings]
    present_ids = []

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_np, face_encoding, tolerance=0.5)
        face_distances = face_recognition.face_distance(known_np, face_encoding)
        if True in matches:
            best_match = int(np.argmin(face_distances))
            if matches[best_match]:
                present_ids.append(known_ids[best_match])

    return list(set(present_ids))  # deduplicate

def is_duplicate_image(image_hash: str, recent_hashes: list) -> bool:
    """Basic anti-spoofing: flag reused classroom photo uploads."""
    return image_hash in recent_hashes
