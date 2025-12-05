from paddleocr import PaddleOCR

# Force CPU-only mode to avoid OneDNN fused_conv2d crashes on Windows
ocr = PaddleOCR(
    use_angle_cls=True,
    lang='en',
    use_gpu=False,
    enable_mkldnn=False,
    cpu_threads=4,
)

def run_ocr(image_path):
    result = ocr.ocr(image_path, cls=True)
    text = []
    for line in result:
        for word_info in line:
            text.append(word_info[1][0])
    return '\n'.join(text)
