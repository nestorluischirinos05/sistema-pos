# ventas/views.py
from rest_framework.decorators import api_view
from rest_framework import generics, status
from rest_framework.response import Response
from .models import TasaCambio, Venta
from productos.models import Producto
from .serializers import TasaCambioSerializer, VentaSerializer
from django.contrib.auth import get_user_model
from rest_framework.permissions import IsAuthenticated
from datetime import date
from django.utils import timezone

User = get_user_model()

# === TASA DE CAMBIO DEL DÍA ===
class TasaCambioHoy(generics.RetrieveAPIView):
    serializer_class = TasaCambioSerializer

    def get_object(self):
        hoy = date.today()
        return TasaCambio.objects.get(fecha=hoy)

    def get(self, request, *args, **kwargs):
        try:
            return super().get(request, *args, **kwargs)
        except TasaCambio.DoesNotExist:
            return Response(
                {'error': 'No se ha registrado la tasa de cambio para hoy. Por favor, regístrela.'},
                status=status.HTTP_404_NOT_FOUND
            )

class TasaCambioCreate(generics.CreateAPIView):
    queryset = TasaCambio.objects.all()
    serializer_class = TasaCambioSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)


# === VENTAS ===
class VentaList(generics.ListAPIView):
    queryset = Venta.objects.all().order_by('-fecha')
    serializer_class = VentaSerializer
    permission_classes = [IsAuthenticated]

class VentaCreate(generics.CreateAPIView):
    queryset = Venta.objects.all()
    serializer_class = VentaSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(cajero=self.request.user)
        
@api_view(['GET'])
def dashboard_stats(request):
    total_productos = Producto.objects.count()
    ventas_hoy = Venta.objects.filter(fecha__date=timezone.now().date()).count()
    bajo_stock = Producto.objects.filter(stock__lt=10).count()  # Ajusta el umbral

    return Response({
        'totalProductos': total_productos,
        'ventasHoy': ventas_hoy,
        'bajoStock': bajo_stock,
    })