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

def run_paddleocr():
    base_data_dir = os.path.join(settings.BASE_DIR, 'data')
    subfolders = ['sample_aadhar', 'sample_pan', 'sample_dl']
    results = {}
    paddle_ocr = PaddleOCR(
        use_angle_cls=True,
        lang='en',
        use_gpu=False,
        enable_mkldnn=False,
        cpu_threads=4,
    )
    for subfolder in subfolders:
        folder_path = os.path.join(base_data_dir, subfolder)
        if not os.path.exists(folder_path):
            continue
        pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]
        for pdf_file in pdf_files:
            pdf_path = os.path.join(folder_path, pdf_file)
            try:
                images = convert_from_path(pdf_path, dpi=300)
            except Exception as e:
                results[f'{subfolder}/{pdf_file}'] = f'Error converting PDF: {e}'
                continue
            page_results = []
            for page_num, img in enumerate(images, 1):
                img_rgb = img.convert("RGB")
                img_path = os.path.join(folder_path, f'temp_page_{page_num}.png')
                img_rgb.save(img_path)
                ocr_outputs = {}
                try:
                    paddle_result = paddle_ocr.ocr(img_path)
                    if paddle_result and isinstance(paddle_result, list) and len(paddle_result) > 0:
                        if isinstance(paddle_result[0], dict) and 'rec_texts' in paddle_result[0]:
                            detected_texts = paddle_result[0]['rec_texts']
                        else:
                            detected_texts = [line[1][0] for line in paddle_result[0]]
                    else:
                        detected_texts = []
                    ocr_outputs['PaddleOCR'] = detected_texts
                except Exception as e:
                    ocr_outputs['PaddleOCR'] = f"Error: {e}"
                page_results.append(ocr_outputs)
                if os.path.exists(img_path):
                    os.remove(img_path)
            results[f'{subfolder}/{pdf_file}'] = page_results
    return results

def ocr_paddleocr(request):
    results = run_paddleocr()
    return render(request, 'ocr_app/ocr_results.html', {'results': results})
