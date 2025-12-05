import os
from django.shortcuts import render, redirect
from django.conf import settings
from .forms import PDFUploadForm
from .utils.file_utils import save_pdf, pdf_to_images
from .utils.ocr_utils import run_ocr
from paddleocr import PaddleOCR
from pdf2image import convert_from_path
from PIL import Image

def upload_pdf(request):
    if request.method == 'POST':
        form = PDFUploadForm(request.POST, request.FILES)
        if form.is_valid():
            pdf_file = form.cleaned_data['pdf_file']
            pdf_path = save_pdf(pdf_file)
            images = pdf_to_images(pdf_path)
            ocr_results = [run_ocr(img_path) for img_path in images]
            request.session['pdf_path'] = pdf_path
            request.session['ocr_results'] = ocr_results
            return redirect('ocr_result')
    else:
        form = PDFUploadForm()
    return render(request, 'ocr_app/upload.html', {'form': form})

def ocr_result(request):
    pdf_path = request.session.get('pdf_path')
    ocr_results = request.session.get('ocr_results', [])
    pdf_url = None
    image_url = None
    if pdf_path:
        relative_path = os.path.relpath(pdf_path, settings.MEDIA_ROOT).replace('\\', '/')
        pdf_url = request.build_absolute_uri(f"{settings.MEDIA_URL}{relative_path}")
        # Try to show the first parsed image if PDF preview fails
        image_path = pdf_path + '_page_1.png'
        if os.path.exists(image_path):
            image_rel = os.path.relpath(image_path, settings.MEDIA_ROOT).replace('\\', '/')
            image_url = request.build_absolute_uri(f"{settings.MEDIA_URL}{image_rel}")
    return render(request, 'ocr_app/result.html', {
        'pdf_url': pdf_url,
        'image_url': image_url,
        'ocr_results': ocr_results,
    })
