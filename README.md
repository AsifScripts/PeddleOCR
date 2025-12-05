# Django PaddleOCR PoC

This project demonstrates PDF upload, image extraction, and OCR using PaddleOCR.

## Features
- Upload multi-page PDF
- Convert PDF pages to images
- Run PaddleOCR on images (CPU)
- Display uploaded PDF and raw OCR text

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run migrations:
   ```bash
   python manage.py migrate
   ```
3. Start server:
   ```bash
   python manage.py runserver
   ```

## Structure
- `ocr_demo/` - Django project
- `ocr_app/` - Main app
- `media/ocr_app/` - Uploaded files
- `ocr_app/utils/` - Utility modules
- `ocr_app/templates/ocr_app/` - HTML templates

## Notes
- Only raw text extraction is implemented for now.
- Add sample PDFs for testing.
