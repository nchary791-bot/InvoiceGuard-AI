
import os
from pathlib import Path
from io import BytesIO

import fitz
import pytesseract
from PIL import Image, ImageOps


# Windows Tesseract configuration
DEFAULT_TESSERACT_PATH = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

TESSERACT_PATH = os.getenv(
    "TESSERACT_CMD",
    DEFAULT_TESSERACT_PATH
)

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


MAX_PAGES = 20
MAX_TEXT_LENGTH = 100_000
MIN_NATIVE_TEXT_LENGTH = 40


def run_ocr(image):
    """Read text from an image using Tesseract."""

    try:
        image = ImageOps.exif_transpose(image)
        image = image.convert("RGB")

        if image.width * image.height > 30_000_000:
            raise ValueError("Image resolution is too large.")

        text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--oem 3 --psm 6",
            timeout=30
        )

        return text.strip()

    except pytesseract.TesseractNotFoundError:
        raise RuntimeError(
            "Tesseract OCR is not installed or its path is incorrect."
        )

    except pytesseract.TesseractError as exc:
        raise RuntimeError(
            f"OCR processing failed: {exc}"
        )


def extract_from_pdf(file_path):
    """Extract native PDF text and OCR scanned pages."""

    extracted_pages = []
    methods = set()

    try:
        document = fitz.open(file_path)

        if document.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        if document.page_count == 0:
            raise ValueError("The PDF contains no pages.")

        if document.page_count > MAX_PAGES:
            raise ValueError(
                f"PDF cannot contain more than {MAX_PAGES} pages."
            )

        for page_number, page in enumerate(document):

            native_text = page.get_text("text").strip()

            if len(native_text) >= MIN_NATIVE_TEXT_LENGTH:
                page_text = native_text
                methods.add("pdf_text")

            else:
                # Render scanned PDF page into an image.
                pixmap = page.get_pixmap(
                    dpi=200,
                    colorspace=fitz.csRGB,
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pixmap.tobytes("png"))
                )

                ocr_text = run_ocr(image)

                # Retain whichever extraction gives more text.
                page_text = (
                    ocr_text
                    if len(ocr_text) > len(native_text)
                    else native_text
                )

                methods.add(
                    "pdf_text+ocr"
                    if native_text and ocr_text
                    else "ocr"
                )

            extracted_pages.append(
                f"--- Page {page_number + 1} ---\n{page_text}"
            )

        document.close()

        return {
            "text": "\n\n".join(extracted_pages)[:MAX_TEXT_LENGTH],
            "method": "+".join(sorted(methods)),
            "pages": len(extracted_pages),
        }

    except (fitz.FileDataError, RuntimeError):
        raise

    except Exception as exc:
        raise ValueError(
            f"Could not process PDF: {exc}"
        )


def extract_from_image(file_path):
    """Extract text from JPG or PNG images."""

    try:
        with Image.open(file_path) as image:

            if image.format not in ("JPEG", "PNG"):
                raise ValueError("Unsupported image format.")

            image.load()

            text = run_ocr(image)

        return {
            "text": text[:MAX_TEXT_LENGTH],
            "method": "ocr",
            "pages": 1,
        }

    except (RuntimeError, ValueError):
        raise

    except Exception as exc:
        raise ValueError(
            f"Could not process image: {exc}"
        )


def extract_invoice_text(file_path):
    """Choose the appropriate extraction method."""

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_from_pdf(file_path)

    if extension in (".jpg", ".jpeg", ".png"):
        return extract_from_image(file_path)

    raise ValueError("Unsupported invoice file format.")
