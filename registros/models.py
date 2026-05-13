from django.db import models
from django.contrib.auth.models import User
import os


def ruta_imagen_deposito(instance, filename):
    ext = filename.split('.')[-1]
    nombre = f"{instance.numero_documento}_{instance.fecha_abono}_{instance.num_operacion}_{instance.deposito_s}".replace(" ", "_").replace("/", "-").replace(":", "-")
    return f"imagenes/depositos/{nombre}.{ext}"


def ruta_imagen_pago(instance, filename):
    ext = filename.split('.')[-1]
    nombre = f"{instance.numero_documento}_{instance.fecha_abono}_{instance.num_operacion}_{instance.deposito_s}".replace(" ", "_").replace("/", "-").replace(":", "-")
    return f"imagenes/pagos/{nombre}.{ext}"


def ruta_imagen_venta(instance, filename):
    ext = filename.split('.')[-1]
    nombre = f"{instance.numero_documento}_{instance.fecha_registro.strftime('%Y%m%d_%H%M%S')}_{instance.real_s}".replace(" ", "_").replace("/", "-").replace(":", "-")
    return f"imagenes/ventas/{nombre}.{ext}"


class Deposito(models.Model):
    TIPO_CHOICES = [
        ('Depósito', 'Depósito'),
        ('Retiro', 'Retiro'),
    ]

    CUENTA_CHOICES = [
        ('Yape Business 950722008', 'Yape Business 950722008'),
        ('BCP Business', 'BCP Business'),
        ('BBVA Business', 'BBVA Business'),
        ('Interbank Business', 'Interbank Business'),
        ('Scotia Business', 'Scotia Business'),
        ('Pago Efectivo', 'Pago Efectivo'),
        ('NIUBIZ', 'NIUBIZ'),
    ]

    fecha_registro = models.DateTimeField(auto_now_add=True)
    numero_documento = models.CharField(max_length=50)
    cliente = models.CharField(max_length=200)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES)
    cuenta = models.CharField(max_length=100, choices=CUENTA_CHOICES)
    fecha_abono = models.DateField()
    num_operacion = models.CharField(max_length=100)
    deposito_s = models.DecimalField(max_digits=12, decimal_places=2)
    comision_s = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    bono_s = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    callbell = models.URLField(max_length=1000, blank=True, null=True)
    observacion_cajero = models.TextField(blank=True, null=True)
    constancia = models.CharField(max_length=100, blank=True, null=True)
    usuario_promotor = models.ForeignKey(User, on_delete=models.PROTECT)
    imagen = models.ImageField(upload_to=ruta_imagen_deposito, blank=True, null=True)

    def __str__(self):
        return f"{self.numero_documento} - {self.cliente}"


class Pago(models.Model):
    TIPO_CHOICES = [
        ('Pagado', 'Pagado'),
        ('Devolución', 'Devolución'),
        ('Retiro', 'Retiro'),
    ]

    CUENTA_CHOICES = Deposito.CUENTA_CHOICES

    fecha_registro = models.DateTimeField(auto_now_add=True)
    numero_documento = models.CharField(max_length=50)
    cliente = models.CharField(max_length=200)
    tipo = models.CharField(max_length=50, choices=TIPO_CHOICES)
    cuenta = models.CharField(max_length=100, choices=CUENTA_CHOICES)
    fecha_abono = models.DateField()
    num_operacion = models.CharField(max_length=100)
    deposito_s = models.DecimalField(max_digits=12, decimal_places=2)
    comision_s = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    bono_s = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    callbell = models.URLField(max_length=1000, blank=True, null=True)
    observacion_cajero = models.TextField(blank=True, null=True)
    constancia = models.CharField(max_length=100, blank=True, null=True)
    usuario_promotor = models.ForeignKey(User, on_delete=models.PROTECT)
    imagen = models.ImageField(upload_to=ruta_imagen_pago, blank=True, null=True)

    def __str__(self):
        return f"{self.numero_documento} - {self.cliente}"


class Venta(models.Model):
    TIPO_CHOICES = [
        ('Apuesta Generada', 'Apuesta Generada'),
        ('Apuesta Pagada', 'Apuesta Pagada'),
        ('Recarga Web', 'Recarga Web'),
        ('Devolución', 'Devolución'),
        ('Retiro', 'Retiro'),
    ]

    TIPO_DOCUMENTO_CHOICES = [
        ('DNI', 'DNI'),
        ('CE', 'CE'),
        ('PASAPORTE', 'PASAPORTE'),
    ]

    PROVEEDOR_CHOICES = [
        ('Lottingo', 'Lottingo'),
        ('Golden Race', 'Golden Race'),
        ('First', 'First'),
        ('BC', 'BC'),
        ('CALIMACO', 'CALIMACO'),
    ]

    fecha_registro = models.DateTimeField(auto_now_add=True)
    tipo = models.CharField(max_length=100, choices=TIPO_CHOICES)
    proveedor = models.CharField(max_length=100, choices=PROVEEDOR_CHOICES)
    id_tx = models.CharField(max_length=100, blank=True, null=True)
    web_id = models.CharField(max_length=100, blank=True, null=True)
    tipo_documento = models.CharField(max_length=50, choices=TIPO_DOCUMENTO_CHOICES)
    numero_documento = models.CharField(max_length=50)
    cliente = models.CharField(max_length=200)
    real_s = models.DecimalField(max_digits=12, decimal_places=2)
    usuario_promotor = models.ForeignKey(User, on_delete=models.PROTECT)
    imagen = models.ImageField(upload_to=ruta_imagen_venta, blank=True, null=True)

    def __str__(self):
        return f"{self.tipo} - {self.cliente}"