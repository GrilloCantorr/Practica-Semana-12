from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import EstudianteForm, AsignacionForm
from .models import Asignacion

@login_required
def registrar_estudiante(request):
    if request.method == 'POST':
        # Procesamiento y validación del formulario
        form = EstudianteForm(request.POST)
        if form.is_valid():
            estudiante = form.save()
            # Almacenar en la sesión el nombre del último registrado
            request.session['ultimo_registrado'] = f"{estudiante.nombres} {estudiante.apellidos}"
            return redirect('registrar_estudiante')
    else:
        form = EstudianteForm()
    
    # Recuperar sesión
    ultimo_registrado = request.session.get('ultimo_registrado', None)
    
    return render(request, 'gestion/registrar_estudiante.html', {
        'form': form,
        'ultimo_registrado': ultimo_registrado
    })

@login_required
def crear_asignacion(request):
    if request.method == 'POST':
        form = AsignacionForm(request.POST)
        if form.is_valid():
            # Guardado manual al utilizar forms.Form
            Asignacion.objects.create(
                docente=form.cleaned_data['docente'],
                estudiante=form.cleaned_data['estudiante'],
                curso=form.cleaned_data['curso'],
                observaciones=form.cleaned_data['observaciones']
            )
            return redirect('crear_asignacion')
    else:
        form = AsignacionForm()
        
    return render(request, 'gestion/crear_asignacion.html', {'form': form})
