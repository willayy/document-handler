import os
import mimetypes
import pytesseract
from ocr import OCR
from pdf2image import convert_from_path

class TesseractOCR(OCR):

    def transcribe(self, pdf_path: str) -> str:
        if not os.path.isfile(pdf_path):
            raise FileNotFoundError(f"The file {pdf_path} does not exist.")
        if not mimetypes.guess_type(pdf_path)[0].startswith('application/pdf'):
            raise ValueError(f"The file {pdf_path} is not a valid PDF file.")
        pages = convert_from_path(pdf_path)
        transcription = ""
        for page_num, page in enumerate(pages,1):
            text = pytesseract.image_to_string(page)
            transcription += f"--- Page {page_num} ---\n{text}\n\n"

        return transcription.strip()
