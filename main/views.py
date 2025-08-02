from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Proyecto
from .forms import ProyectoForm

# Create your views here.

def home(request):
    """Vista para la landing page principal"""
    return render(request, 'main/home.html')

def sobre_mi(request):
    """Vista para la página sobre mí"""
    return render(request, 'main/sobre_mi.html')

def contactame(request):
    """Vista para la página de contacto"""
    return render(request, 'main/contactame.html')

def proyectos_list(request):
    """Vista para listar todos los proyectos"""
    proyectos = Proyecto.objects.all()
    return render(request, 'main/proyectos_list.html', {'proyectos': proyectos})

def proyecto_create(request):
    """Vista para crear un nuevo proyecto"""
    if request.method == 'POST':
        form = ProyectoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto creado exitosamente.')
            return redirect('proyectos_list')
    else:
        form = ProyectoForm()
    
    return render(request, 'main/proyecto_form.html', {'form': form, 'title': 'Crear Proyecto'})

def proyecto_edit(request, pk):
    """Vista para editar un proyecto existente"""
    proyecto = get_object_or_404(Proyecto, pk=pk)
    if request.method == 'POST':
        form = ProyectoForm(request.POST, request.FILES, instance=proyecto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto actualizado exitosamente.')
            return redirect('proyectos_list')
    else:
        form = ProyectoForm(instance=proyecto)
    
    return render(request, 'main/proyecto_form.html', {'form': form, 'title': 'Editar Proyecto'})

def proyecto_delete(request, pk):
    """Vista para eliminar un proyecto"""
    proyecto = get_object_or_404(Proyecto, pk=pk)
    if request.method == 'POST':
        proyecto.delete()
        messages.success(request, 'Proyecto eliminado exitosamente.')
        return redirect('proyectos_list')
    
    return render(request, 'main/proyecto_confirm_delete.html', {'proyecto': proyecto})
