from django.urls import path
from . import views

urlpatterns = [
    path('estudiante/nuevo/', views.registrar_estudiante, name='registrar_estudiante'),
    path('asignacion/nueva/', views.crear_asignacion, name='crear_asignacion'),
]
