# inventario/serializers.py
from rest_framework import serializers
from .models import EntradaInventario
from productos.models import Producto

class EntradaInventarioSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)
    creado_por_nombre = serializers.CharField(source='creado_por.get_full_name', read_only=True)

    class Meta:
        model = EntradaInventario
        fields = [
            'id',
            'producto',
            'producto_nombre',
            'cantidad',
            'precio_compra_usd',
            'costo_total_usd',
            'fecha',
            'creado_por',
            'creado_por_nombre',
            'motivo'
        ]
        read_only_fields = ['fecha', 'creado_por', 'producto_nombre', 'creado_por_nombre']

    def validate(self, data):
        producto = data['producto']
        if producto.stock < 0:
            raise serializers.ValidationError("El stock del producto no puede ser negativo.")
        return data

    @property
    def costo_total_usd(self):
        return self.cantidad * self.precio_compra_usd