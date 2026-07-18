from fastapi import FastAPI, UploadFile, File
from ultralytics import YOLO
from database import SessionLocal, Base, engine
import models

import shutil
import os
from datetime import datetime


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Smart Attendance System"
)


model = YOLO("../models/yolov8n.pt")


@app.get("/")
def home():
    return {
        "message": "AI Smart Attendance System API Running"
    }


@app.post("/detect")
async def detect_person(file: UploadFile = File(...)):

    file_path = "temp.jpg"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    results = model(file_path)

    persons = 0

    for result in results:
        for cls in result.boxes.cls:
            if int(cls) == 0:
                persons += 1


    db = SessionLocal()

    attendance = models.Attendance(
        student_name="Detected Students",
        date=str(datetime.now().date()),
        status=f"{persons} persons detected"
    )

    db.add(attendance)
    db.commit()
    db.close()


    os.remove(file_path)


    return {
        "persons_detected": persons,
        "attendance_saved": True
    }