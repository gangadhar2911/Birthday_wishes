from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('gallery/', views.gallery),
    path('message/', views.message),
    path('surprise/', views.surprise),
    path('love/', views.love, name='love'),
    path('promises/', views.promises, name='promises'),
    
]