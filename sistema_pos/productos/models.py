# productos/models.py
from django.db import models

# ====== CATEGORÍA ======
class Categoria(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"


# ====== UNIDAD DE MEDIDA ======
class UnidadMedida(models.Model):
    nombre = models.CharField(max_length=20)  # Ej: Unidad, Kg, Litro, Caja
    abreviatura = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.abreviatura})"

    class Meta:
        verbose_name = "Unidad de Medida"
        verbose_name_plural = "Unidades de Medida"


# ====== PRODUCTO ======
class Producto(models.Model):
    codigo = models.CharField(max_length=50, unique=True)  # Código de barras o interno
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    unidad = models.ForeignKey(UnidadMedida, on_delete=models.SET_NULL, null=True, blank=True)
    precio_usd = models.DecimalField(max_digits=10, decimal_places=2)  # Precio base en $
    stock = models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        
class Rol(models.Model):
    codigo = models.CharField(max_length=20, unique=True)  # admin, cajero
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Rol"
        verbose_name_plural = "Roles"