# productos/serializers.py
from rest_framework import serializers
from .models import Categoria, UnidadMedida, Producto

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class UnidadMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnidadMedida
        fields = '__all__'

class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True, allow_null=True)
    unidad_nombre = serializers.CharField(source='unidad.nombre', read_only=True, allow_null=True)

    class Meta:
        model = Producto
        fields = [
            'id',
            'codigo',
            'nombre',
            'descripcion',
            'categoria',
            'categoria_nombre',
            'unidad',
            'unidad_nombre',
            'precio_usd',
            'stock',
            'activo'
        ]