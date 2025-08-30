# inventario/models.py
from django.db import models
from django.contrib.auth import get_user_model
from productos.models import Producto

User = get_user_model()

class EntradaInventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    precio_compra_usd = models.DecimalField(max_digits=10, decimal_places=2)  # Precio por unidad
    fecha = models.DateTimeField(auto_now_add=True)
    creado_por = models.ForeignKey(User, on_delete=models.PROTECT)
    motivo = models.CharField(max_length=100, blank=True)  # Ej: "Compra", "Ajuste", "Devolución"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # ✅ Sumar al stock del producto
        self.producto.stock += self.cantidad
        self.producto.save()

    @property
    def costo_total_usd(self):
        return self.cantidad * self.precio_compra_usd

    def __str__(self):
        return f"{self.cantidad} × {self.producto.nombre} a ${self.precio_compra_usd} c/u"
