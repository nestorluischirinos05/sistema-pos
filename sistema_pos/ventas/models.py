# backend/ventas/models.py
from django.db import models
from django.contrib.auth import get_user_model
from productos.models import Producto  # Importa desde la app productos
from productos.models import Categoria, UnidadMedida  # Opcional, si necesitas en ventas

User = get_user_model()

# ====== TASA DE CAMBIO DIARIA ======
class TasaCambio(models.Model):
    fecha = models.DateField(auto_now_add=True)
    tasa = models.DecimalField(max_digits=10, decimal_places=2)  # Bs por 1 USD
    creado_por = models.ForeignKey(User, on_delete=models.PROTECT)
    observaciones = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('fecha',)  # Una tasa por día
        verbose_name = "Tasa de Cambio"
        verbose_name_plural = "Tasas de Cambio"

    def __str__(self):
        return f"{self.fecha}: {self.tasa} Bs/USD"


# ====== VENTA ======
class Venta(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('completada', 'Completada'),
        ('anulada', 'Anulada'),
    ]

    numero_factura = models.CharField(max_length=20, unique=True)
    fecha = models.DateTimeField(auto_now_add=True)
    cajero = models.ForeignKey(User, on_delete=models.PROTECT, related_name='ventas_realizadas')
    cliente_nombre = models.CharField(max_length=100, blank=True, null=True)
    cliente_dni = models.CharField(max_length=20, blank=True, null=True)
    tasa_cambio = models.ForeignKey(TasaCambio, on_delete=models.PROTECT)
    total_bs = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(max_length=15, choices=ESTADO_CHOICES, default='completada')

    def __str__(self):
        return f"Factura {self.numero_factura} - {self.total_bs} Bs"

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"
        ordering = ['-fecha']


# ====== DETALLE DE VENTA ======
class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio_usd = models.DecimalField(max_digits=10, decimal_places=2)
    precio_bs = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal_bs = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.cantidad} × {self.producto.nombre}"

    class Meta:
        verbose_name = "Detalle de Venta"
        verbose_name_plural = "Detalles de Venta"
