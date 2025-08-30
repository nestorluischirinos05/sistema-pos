# usuarios/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('login/', views.LoginView.as_view(), name='login'),
    #path('registro/', views.registro_usuario, name='registro'),
]