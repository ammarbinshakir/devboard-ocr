from fastapi import FastAPI
from app.routes import ocr

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = FastAPI(title="DevBoard OCR+")

app.include_router(ocr.router, prefix="/ocr")
