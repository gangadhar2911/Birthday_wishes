from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('gallery/', views.gallery, name='gallery'),
    path('message/', views.message, name='message'),
    path('surprise/', views.surprise, name='surprise'),
    path('love/', views.love, name='love'),
    path('promises/', views.promises, name='promises'), 
]