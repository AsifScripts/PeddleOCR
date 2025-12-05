import os
from django.conf import settings
from pdf2image import convert_from_path
from PIL import Image

def save_pdf(pdf_file):
    save_dir = os.path.join(settings.MEDIA_ROOT, 'ocr_app')
    os.makedirs(save_dir, exist_ok=True)
    # Remove all previous files in the save_dir
    for f in os.listdir(save_dir):
        file_path = os.path.join(save_dir, f)
        if os.path.isfile(file_path):
            os.remove(file_path)
    pdf_path = os.path.join(save_dir, pdf_file.name)
    with open(pdf_path, 'wb+') as destination:
        for chunk in pdf_file.chunks():
            destination.write(chunk)
    # Ensure the file is readable by all users
    try:
        os.chmod(pdf_path, 0o644)
    except Exception as e:
        print(f"Warning: Could not set file permissions for {pdf_path}: {e}")
    return pdf_path

def pdf_to_images(pdf_path):
    images = convert_from_path(pdf_path)
    image_paths = []
    for i, img in enumerate(images):
        img_path = pdf_path + f'_page_{i+1}.png'
        img.save(img_path, 'PNG')
        image_paths.append(img_path)
    return image_paths
