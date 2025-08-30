# inventario/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('entradas/', views.EntradaInventarioListCreate.as_view(), name='entrada-list-create'),
]

# inventario/urls.py
#from django.urls import path
#from . import views

#urlpatterns = [
    #path('entradas/', views.EntradaInventarioListCreate.as_view(), name='entrada-list-create'),
    #path('entradas/<int:pk>/', views.EntradaInventarioDetail.as_view(), name='entrada-detail'),
#]