# Django PaddleOCR PoC

This project demonstrates PDF upload, image extraction, and OCR using PaddleOCR 2.7.x (CPU-only configuration).

## Docker Image
- asif1bit/paddleocr-demo

## Features
- Upload a single PDF from the browser (previous uploads are discarded automatically)
- Convert every PDF page to PNG snapshots for inspection
- Run PaddleOCR on the generated images using CPU (MKL-DNN disabled to avoid OneDNN crashes on Windows)
- Show the extracted text per page alongside the first-page preview image
- Provide a temporary link to download/open the uploaded PDF in a new tab

## Screenshots
### Home
 <img width="1160" height="302" alt="image" src="https://github.com/user-attachments/assets/d89ee267-bc48-42a9-9b72-ab26fc0fe105" />

### Result (PDf to Image)
 <img width="1498" height="829" alt="image" src="https://github.com/user-attachments/assets/e6cb861f-850f-4171-a0d6-b40dc7ec1e72" />

### Result (Image to Text)
 <img width="1524" height="813" alt="image" src="https://github.com/user-attachments/assets/c456bee5-e92b-4cd4-baf1-dd0626d17c12" />

### Uploaded Pdf
 <img width="1651" height="733" alt="image" src="https://github.com/user-attachments/assets/b9a436f5-8f19-4203-a81b-8895f9019e56" />

## Setup
1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

2. Install dependencies (make sure wheel packages build successfully on Windows; reinstall PaddleOCR/PaddlePaddle if pip reports conflicts):
   ```bash
   pip install -r requirements.txt
   ```

3. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

5. Visit `http://127.0.0.1:8000/`, upload a PDF, and review the OCR results, first-page image, and PDF link on the results page.

## Structure
- `ocr_demo/` - Django project
- `ocr_app/` - Main app
- `media/ocr_app/` - Uploaded files (only the latest upload is kept)
- `ocr_app/utils/` - Utility modules
- `ocr_app/templates/ocr_app/` - HTML templates

## Notes
- The project keeps only the most recently uploaded PDF/PNG set to simplify testing.
- PaddleOCR is initialised with `enable_mkldnn=False` and `cpu_threads=4` to work around OneDNN fused-conv crashes on some Windows setups.
- Additional structured-field parsing (e.g., Aadhaar/PAN/DL JSON output) is not implemented yet.
- Add your own sample PDFs under `media/ocr_app/` or upload via the UI for testing.
