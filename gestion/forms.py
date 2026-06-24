from django import forms
import re
from .models import Estudiante, Docente, Asignacion

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['matricula', 'nombres', 'apellidos', 'correo_institucional', 'semestre']

    # Validación mediante Expresiones Regulares
    def clean_correo_institucional(self):
        correo = self.cleaned_data.get('correo_institucional')
        # Verificar que el correo termine en un dominio universitario
        if not re.search(r'@universidad\.edu\.pe$', correo):
            raise forms.ValidationError("El correo debe terminar en @universidad.edu.pe")
        return correo

    # Sanitización de datos
    def clean_nombres(self):
        nombres = self.cleaned_data.get('nombres', '')
        return nombres.strip().lower()

    def clean_apellidos(self):
        apellidos = self.cleaned_data.get('apellidos', '')
        return apellidos.strip().lower()

class AsignacionForm(forms.Form):
    # Formulario clásico (forms.Form) con campos desplegables
    docente = forms.ModelChoiceField(queryset=Docente.objects.all(), label="Docente")
    estudiante = forms.ModelChoiceField(queryset=Estudiante.objects.all(), label="Estudiante")
    curso = forms.CharField(max_length=100, label="Curso")
    observaciones = forms.CharField(widget=forms.Textarea, required=False, label="Observaciones")

    # Validación a nivel de formulario cruzado
    def clean(self):
        cleaned_data = super().clean()
        docente = cleaned_data.get('docente')
        
        # Asegurar que no se asigne a un Docente Inactivo
        if docente and docente.estado == 'Inactivo':
            self.add_error('docente', "No se puede asignar un estudiante a un docente con estado 'Inactivo'.")
        
        return cleaned_data
