# ventas/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model
from productos.models import Producto
from .models import TasaCambio, Venta, DetalleVenta

User = get_user_model()

class TasaCambioSerializer(serializers.ModelSerializer):
    creado_por_nombre = serializers.CharField(source='creado_por.get_full_name', read_only=True)

    class Meta:
        model = TasaCambio
        fields = ['id', 'fecha', 'tasa', 'creado_por', 'creado_por_nombre', 'observaciones']

class DetalleVentaSerializer(serializers.ModelSerializer):
    producto_codigo = serializers.CharField(source='producto.codigo', read_only=True)
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)
    producto_unidad = serializers.CharField(source='producto.unidad.abreviatura', read_only=True, allow_null=True)

    class Meta:
        model = DetalleVenta
        fields = [
            'id',
            'venta',
            'producto',
            'producto_codigo',
            'producto_nombre',
            'producto_unidad',
            'cantidad',
            'precio_usd',
            'precio_bs',
            'subtotal_bs'
        ]

class VentaSerializer(serializers.ModelSerializer):
    cajero_nombre = serializers.CharField(source='cajero.get_full_name', read_only=True)
    tasa_cambio_valor = serializers.DecimalField(source='tasa_cambio.tasa', max_digits=10, decimal_places=2, read_only=True)
    detalles = DetalleVentaSerializer(many=True, read_only=True)

    class Meta:
        model = Venta
        fields = [
            'id',
            'numero_factura',
            'fecha',
            'cajero',
            'cajero_nombre',
            'cliente_nombre',
            'cliente_dni',
            'tasa_cambio',
            'tasa_cambio_valor',
            'total_bs',
            'estado',
            'detalles'
        ]
        read_only_fields = ['numero_factura', 'fecha', 'total_bs', 'estado']

    def create(self, validated_data):
        # Generar número de factura automático
        from datetime import datetime
        fecha = datetime.now().strftime('%Y%m%d')
        ultima_venta = Venta.objects.filter(numero_factura__startswith=f'FAC-{fecha}').order_by('numero_factura').last()
        if ultima_venta:
            secuencia = int(ultima_venta.numero_factura.split('-')[-1]) + 1
        else:
            secuencia = 1
        validated_data['numero_factura'] = f'FAC-{fecha}-{secuencia:04d}'

        # Calcular total_bs desde los detalles
        detalles_data = self.context['request'].data.get('detalles', [])
        total_bs = sum(item['subtotal_bs'] for item in detalles_data)

        validated_data['total_bs'] = total_bs
        venta = Venta.objects.create(**validated_data)

        # Crear detalles
        for item in detalles_data:
            producto = Producto.objects.get(id=item['producto'])
            DetalleVenta.objects.create(
                venta=venta,
                producto=producto,
                cantidad=item['cantidad'],
                precio_usd=producto.precio_usd,
                precio_bs=item['precio_bs'],
                subtotal_bs=item['subtotal_bs']
            )
        return venta