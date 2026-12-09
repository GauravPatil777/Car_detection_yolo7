
import io
from contextlib import asynccontextmanager

from fastapi import FastAPI, UploadFile, File, Query, HTTPException
from PIL import Image, UnidentifiedImageError
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.detector import CarDetector
from app.db import save_scan, get_history


MAX_FILE_SIZE = 5 * 1024 * 1024
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png"}
ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the YOLO model once when the API starts and release it on shutdown."""
    app.state.detector = CarDetector("yolo11n.pt")
    yield


app = FastAPI(
    title="Car Detection API",
    version="1.0.0",
    lifespan=lifespan
)

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


@app.get("/")
def home():
    """Serve the single-page car detection web application."""
    return FileResponse(STATIC_DIR / "index.html")

def validate_image(file_content, content_type):
    """Validate image type, size, and integrity before running detection."""
    if content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Only JPEG and PNG images are allowed."
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File too large. Maximum allowed size is 5 MB."
        )

    try:
        image = Image.open(io.BytesIO(file_content))

        if image.format not in ALLOWED_IMAGE_FORMATS:
            raise HTTPException(
                status_code=400,
                detail="Invalid image format. Only JPEG and PNG are allowed."
            )

        image.verify()

        image = Image.open(io.BytesIO(file_content))
        image.load()

        return image.convert("RGB")

    except HTTPException:
        raise

    except (UnidentifiedImageError, OSError, ValueError, SyntaxError):
        raise HTTPException(
            status_code=400,
            detail="Corrupted or invalid image. Please upload a valid JPEG or PNG."
        )

@app.post("/api/v1/detect-cars")
def detect_cars(
    file: UploadFile = File(...),
    conf_threshold: float = Query(default=0.35, ge=0.1, le=0.95)
):
    """Accept an image, detect cars, and save the scan result in MongoDB."""
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG and PNG images are supported."
        )

    content = file.file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File too large. Maximum allowed size is 5 MB."
        )

    image = validate_image(content, file.content_type)

    result = app.state.detector.detect(
        image,
        conf_threshold=conf_threshold
    )
    print(result)
    save_scan({
        "filename": file.filename,
        "conf_threshold": conf_threshold,
        **result
    })

    return result


@app.get("/api/v1/history")
def detection_history(
    limit: int = Query(default=10, ge=1, le=100)
):
    """Return the latest detection scans stored in MongoDB."""
    return {
        "history": get_history(limit)
    }


@app.get("/health")
def health_check():
    """Report API health and whether the YOLO model is loaded."""
    return {
        "status": "ok",
        "model_loaded": hasattr(app.state, "detector")
    }
