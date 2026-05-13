from django.contrib import admin
from .models import Deposito, Pago, Venta

admin.site.register(Deposito)
admin.site.register(Pago)
admin.site.register(Venta)