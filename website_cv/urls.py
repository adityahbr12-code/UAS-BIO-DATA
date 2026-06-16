from django.contrib import admin
from django.urls import path
from cv.views import cv_view  # Mengambil fungsi tampilan dari app cv

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', cv_view, name='cv'),  # Halaman utama web langsung menampilkan CV
]