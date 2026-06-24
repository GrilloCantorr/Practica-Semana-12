from django.db import models

class Docente(models.Model):
    ESTADO_CHOICES = [
        ('Activo', 'Activo'),
        ('Inactivo', 'Inactivo'),
    ]
    dni = models.CharField(max_length=8, unique=True, verbose_name="DNI")
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='Activo')

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"

class Estudiante(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo_institucional = models.EmailField(unique=True)
    semestre = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.nombres} {self.apellidos} - {self.matricula}"

class Asignacion(models.Model):
    # Tabla Pivote con ForeignKey a Docente y Estudiante
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    fecha_asignacion = models.DateField(auto_now_add=True)
    curso = models.CharField(max_length=100)
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.estudiante} asignado a {self.docente} en {self.curso}"
