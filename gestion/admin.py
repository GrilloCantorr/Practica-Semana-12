from django.contrib import admin
from django.db.models import F
from .models import Docente, Estudiante, Asignacion

@admin.register(Docente)
class DocenteAdmin(admin.ModelAdmin):
    list_display = ('dni', 'nombres', 'apellidos', 'especialidad', 'estado', 'cantidad_estudiantes')
    list_filter = ('estado', 'especialidad')
    search_fields = ('dni', 'nombres', 'apellidos')

    # Campo Calculado
    @admin.display(description='Estudiantes Asignados')
    def cantidad_estudiantes(self, obj):
        return Asignacion.objects.filter(docente=obj).count()

# Acción Masiva personalizada
@admin.action(description='Actualizar semestre al siguiente nivel')
def promover_semestre(modeladmin, request, queryset):
    # Actualización masiva eficiente sumando 1 al semestre
    queryset.update(semestre=F('semestre') + 1)

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    # No exponemos id ni contraseñas, solo campos seguros e informativos
    list_display = ('matricula', 'nombres', 'apellidos', 'correo_institucional', 'semestre')
    list_filter = ('semestre',)
    search_fields = ('matricula', 'nombres', 'apellidos', 'correo_institucional')
    actions = [promover_semestre]

@admin.register(Asignacion)
class AsignacionAdmin(admin.ModelAdmin):
    list_display = ('docente', 'estudiante', 'curso', 'fecha_asignacion')
    list_filter = ('fecha_asignacion', 'curso')
    search_fields = ('docente__nombres', 'estudiante__nombres', 'curso')
