from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('registrate/', views.registrar_usuario, name='registrar_usuario'),

    path('registro/', views.menu_registro, name='menu_registro'),
    path('reporte/', views.menu_reporte, name='menu_reporte'),

    path('venta/', views.registrar_venta, name='registrar_venta'),
    path('deposito/', views.registrar_deposito, name='registrar_deposito'),
    path('pagos/', views.registrar_pago, name='registrar_pago'),

    path('db/ventas/', views.db_ventas, name='db_ventas'),
    path('db/depositos/', views.db_depositos, name='db_depositos'),
    path('db/pagos/', views.db_pagos, name='db_pagos'),

    path('descargar/ventas/', views.descargar_ventas, name='descargar_ventas'),
    path('descargar/depositos/', views.descargar_depositos, name='descargar_depositos'),
    path('descargar/pagos/', views.descargar_pagos, name='descargar_pagos'),
]