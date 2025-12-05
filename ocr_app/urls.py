from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_pdf, name='upload_pdf'),
    path('result/', views.ocr_result, name='ocr_result'),
]
