from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import os

from services.pdf_reader import extract_pdf_text
from services.ocr_reader import extract_image_text
from services.scheduler import generate_schedule

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@app.get("/")
def home():

    return {
        "message": "Schedule Microservice Running"
    }


@app.post("/generate-schedule")
async def generate_schedule_endpoint(
    file: UploadFile = File(...),
    instruction: str = Form(...)
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as f:
        f.write(await file.read())

    if file.filename.lower().endswith(".pdf"):

        print("PDF EXTRACTION STARTED")

        syllabus_text = extract_pdf_text(
            file_path
        )

        print("PDF EXTRACTION COMPLETED")

    else:

        print("OCR STARTED")

        syllabus_text = extract_image_text(
            file_path
        )

        print("OCR COMPLETED")

    schedule = generate_schedule(
        syllabus_text,
        instruction
    )

    return {
        "filename": file.filename,
        "instruction": instruction,
        "schedule": schedule
    }