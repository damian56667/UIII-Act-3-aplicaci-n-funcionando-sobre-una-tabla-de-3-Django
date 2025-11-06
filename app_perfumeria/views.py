from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado
from django.urls import reverse

def inicio_perfumeria(request):
    return render(request, 'inicio.html')

# Mostrar lista de empleados
def ver_empleado(request):
    empleados = Empleado.objects.all().order_by('id')
    return render(request, 'empleado/ver_empelado.html', {'empleados': empleados})

# Formulario para agregar empleado (GET muestra formulario, POST guarda)
def agregar_empleado(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        fecha_nacimiento = request.POST.get('fecha_nacimiento') or None
        puesto = request.POST.get('puesto')
        telefono = request.POST.get('telefono')
        email = request.POST.get('email')
        fecha_contratacion = request.POST.get('fecha_contratacion') or None

        Empleado.objects.create(
            nombre=nombre,
            apellido=apellido,
            fecha_nacimiento=fecha_nacimiento,
            puesto=puesto,
            telefono=telefono,
            email=email,
            fecha_contratacion=fecha_contratacion,
            activo=True
        )
        return redirect('ver_empleado')
    return render(request, 'empleado/agregar_empelado.html')

# Mostrar formulario de actualización con datos actuales
def actualizar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    return render(request, 'empleado/actualizar_empelado.html', {'empleado': empleado})

# Procesar la actualización (separado según tu petición)
def realizar_actualizacion_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    if request.method == 'POST':
        empleado.nombre = request.POST.get('nombre')
        empleado.apellido = request.POST.get('apellido')
        empleado.fecha_nacimiento = request.POST.get('fecha_nacimiento') or None
        empleado.puesto = request.POST.get('puesto')
        empleado.telefono = request.POST.get('telefono')
        empleado.email = request.POST.get('email')
        empleado.fecha_contratacion = request.POST.get('fecha_contratacion') or None
        activo_val = request.POST.get('activo')
        empleado.activo = True if activo_val == 'on' else False
        empleado.save()
        return redirect('ver_empleado')
    return redirect('actualizar_empleado', empleado_id=empleado.id)

# Borrar empleado (confirmación GET -> borrar en POST)
def borrar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('ver_empleado')
    return render(request, 'empleado/borrar_empelado.html', {'empleado': empleado})