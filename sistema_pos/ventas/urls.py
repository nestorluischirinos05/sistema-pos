# ventas/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Tasa de cambio
    path('tasa-hoy/', views.TasaCambioHoy.as_view(), name='tasa-hoy'),
    path('tasa/', views.TasaCambioCreate.as_view(), name='tasa-create'),

    # Ventas
    path('', views.VentaList.as_view(), name='venta-list'),
    path('crear/', views.VentaCreate.as_view(), name='venta-crear'),
    path('stats/', views.dashboard_stats, name='dashboard-stats'),
]