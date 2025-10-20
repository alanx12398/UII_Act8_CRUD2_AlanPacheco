from django.shortcuts import render, redirect, get_object_or_404
from .models import Profesor

def index(request):
    profesor = Profesor.objects.all()
    return render(request, 'listar_profesor.html', {'profesor': profesor})

def ver_profesor(request, id):
    profesor = get_object_or_404(Profesor, id=id)
    return render(request, 'ver_profesor.html', {'profesor': profesor})


def agregar_profesor(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        correo = request.POST['correo']
        Profesor.objects.create(nombre=nombre, correo=correo)
        return redirect('inicio')
    return render(request, 'agregar_profesor.html')

# Editar estudiante
def editar_profesor(request, id):
    profesor = get_object_or_404(Profesor, id=id)
    if request.method == 'POST':
        profesor.nombre = request.POST['nombre']
        profesor.correo = request.POST['correo']
        profesor.save()
        return redirect('inicio')
    return render(request, 'editar_profesor.html', {'profesor': profesor})

# Borrar estudiante
def borrar_profesor(request, id):
    profesor = get_object_or_404(Profesor, id=id)
    if request.method == 'POST':
        profesor.delete()
        return redirect('inicio')
    return render(request, 'borrar_profesor.html', {'profesor': profesor})
