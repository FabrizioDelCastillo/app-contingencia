from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from openpyxl import Workbook

from .forms import DepositoForm, PagoForm, VentaForm, RegistroUsuarioForm
from .models import Deposito, Pago, Venta


@login_required
def home(request):
    return render(request, 'registros/home.html')

def registrar_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            form.save()
            return render(request, 'registros/registro_usuario.html', {
                'form': RegistroUsuarioForm(),
                'mensaje_ok': 'USUARIO CREADO CORRECTAMENTE, ESPERANDO RESPUESTA DEL ADM.'
            })

    else:
        form = RegistroUsuarioForm()

    return render(request, 'registros/registro_usuario.html', {
        'form': form
    })


@login_required
def menu_registro(request):
    return render(request, 'registros/menu_registro.html')


@login_required
def menu_reporte(request):
    return render(request, 'registros/menu_reporte.html')


@login_required
def registrar_deposito(request):
    if request.method == 'POST':
        form = DepositoForm(request.POST, request.FILES)

        if form.is_valid():
            registro = form.save(commit=False)
            registro.usuario_promotor = request.user
            registro.save()

            messages.success(request, 'Depósito registrado correctamente.')
            return redirect('registrar_deposito')
    else:
        form = DepositoForm()

    return render(request, 'registros/formulario.html', {
        'form': form,
        'titulo': 'Registrar Depósito',
        'boton': 'Guardar Depósito'
    })


@login_required
def registrar_pago(request):
    if request.method == 'POST':
        form = PagoForm(request.POST, request.FILES)

        if form.is_valid():
            registro = form.save(commit=False)
            registro.usuario_promotor = request.user
            registro.save()

            messages.success(request, 'Pago registrado correctamente.')
            return redirect('registrar_pago')
    else:
        form = PagoForm()

    return render(request, 'registros/formulario.html', {
        'form': form,
        'titulo': 'Registrar Pago',
        'boton': 'Guardar Pago'
    })


@login_required
def registrar_venta(request):
    if request.method == 'POST':
        form = VentaForm(request.POST, request.FILES)

        if form.is_valid():
            registro = form.save(commit=False)
            registro.usuario_promotor = request.user
            registro.save()

            messages.success(request, 'Venta registrada correctamente.')
            return redirect('registrar_venta')
    else:
        form = VentaForm()

    return render(request, 'registros/formulario.html', {
        'form': form,
        'titulo': 'Registrar Venta',
        'boton': 'Guardar Venta'
    })


@login_required
def db_ventas(request):
    registros = Venta.objects.all().order_by('-id')
    return render(request, 'registros/db_ventas.html', {
        'registros': registros
    })


@login_required
def db_depositos(request):
    registros = Deposito.objects.all().order_by('-id')
    return render(request, 'registros/db_depositos.html', {
        'registros': registros
    })


@login_required
def db_pagos(request):
    registros = Pago.objects.all().order_by('-id')
    return render(request, 'registros/db_pagos.html', {
        'registros': registros
    })


def crear_excel_ventas(registros):
    wb = Workbook()
    ws = wb.active
    ws.title = "Ventas"

    ws.append([
        'ID',
        'Fecha Registro',
        'Tipo',
        'Proveedor',
        'ID-TX',
        'WEB-ID',
        'Tipo Documento',
        'Número Documento',
        'Cliente',
        'Real S/',
        'Usuario / Promotor',
        'Imagen'
    ])

    for r in registros:
        ws.append([
            r.id,
            r.fecha_registro.strftime('%Y-%m-%d %H:%M:%S') if r.fecha_registro else '',
            r.tipo,
            r.proveedor,
            r.id_tx,
            r.web_id,
            r.tipo_documento,
            r.numero_documento,
            r.cliente,
            float(r.real_s),
            r.usuario_promotor.username,
            r.imagen.url if r.imagen else '',
        ])

    return wb


def crear_excel_depositos(registros):
    wb = Workbook()
    ws = wb.active
    ws.title = "Depositos"

    ws.append([
        'ID',
        'Fecha Registro',
        'Número Documento',
        'Cliente',
        'Tipo',
        'Cuenta',
        'Fecha Abono',
        'Num. Operacion',
        'Deposito S/',
        'Comision S/',
        'Bono S/',
        'CALLBELL',
        'Observacion Cajero',
        'Constancia',
        'Usuario / Promotor',
        'Imagen'
    ])

    for r in registros:
        ws.append([
            r.id,
            r.fecha_registro.strftime('%Y-%m-%d %H:%M:%S') if r.fecha_registro else '',
            r.numero_documento,
            r.cliente,
            r.tipo,
            r.cuenta,
            r.fecha_abono.strftime('%Y-%m-%d') if r.fecha_abono else '',
            r.num_operacion,
            float(r.deposito_s),
            float(r.comision_s),
            float(r.bono_s),
            r.callbell,
            r.observacion_cajero,
            r.constancia,
            r.usuario_promotor.username,
            r.imagen.url if r.imagen else '',
        ])

    return wb


def crear_excel_pagos(registros):
    wb = Workbook()
    ws = wb.active
    ws.title = "Pagos"

    ws.append([
        'ID',
        'Fecha Registro',
        'Número Documento',
        'Cliente',
        'Tipo',
        'Cuenta',
        'Fecha Abono',
        'Num. Operacion',
        'Deposito S/',
        'Comision S/',
        'Bono S/',
        'CALLBELL',
        'Observacion Cajero',
        'Constancia',
        'Usuario / Promotor',
        'Imagen'
    ])

    for r in registros:
        ws.append([
            r.id,
            r.fecha_registro.strftime('%Y-%m-%d %H:%M:%S') if r.fecha_registro else '',
            r.numero_documento,
            r.cliente,
            r.tipo,
            r.cuenta,
            r.fecha_abono.strftime('%Y-%m-%d') if r.fecha_abono else '',
            r.num_operacion,
            float(r.deposito_s),
            float(r.comision_s),
            float(r.bono_s),
            r.callbell,
            r.observacion_cajero,
            r.constancia,
            r.usuario_promotor.username,
            r.imagen.url if r.imagen else '',
        ])

    return wb


@login_required
def descargar_ventas(request):
    registros = Venta.objects.all().order_by('id')
    wb = crear_excel_ventas(registros)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="ventas.xlsx"'
    wb.save(response)

    return response


@login_required
def descargar_depositos(request):
    registros = Deposito.objects.all().order_by('id')
    wb = crear_excel_depositos(registros)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="depositos.xlsx"'
    wb.save(response)

    return response


@login_required
def descargar_pagos(request):
    registros = Pago.objects.all().order_by('id')
    wb = crear_excel_pagos(registros)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="pagos.xlsx"'
    wb.save(response)

    return response