# inventario/views.py
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import EntradaInventario
from .serializers import EntradaInventarioSerializer

class EntradaInventarioListCreate(generics.ListCreateAPIView):
    queryset = EntradaInventario.objects.all().order_by('-fecha')
    serializer_class = EntradaInventarioSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(creado_por=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                'message': 'Entrada de inventario registrada exitosamente.',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED,
            headers=headers
        )