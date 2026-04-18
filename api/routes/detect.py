from fastapi import APIRouter, UploadFile, File, Form
from pathlib import Path
import shutil
import uuid

from api.services.analyzer import run_detection

router = APIRouter()

UPLOAD_DIR = Path("temp_uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/")
async def detect(
    file: UploadFile = File(...),
    ig_user: str = Form(None),
    threshold: float = Form(0.88),
):
    temp_path = UPLOAD_DIR / f"{uuid.uuid4()}_{file.filename}"

    with temp_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = run_detection(
        media_path=temp_path,
        ig_user=ig_user,
        threshold=threshold
    )

    return result   