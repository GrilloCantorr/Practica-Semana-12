# Sistema de Gestión Académica - Práctica Semana 12

Este proyecto es un sistema de gestión académica construido con **Python 3.11+** y **Django 5.x**, como parte del desarrollo de la Práctica de la Semana 12.

## Características Implementadas:

1. **Modelado de Base de Datos (`models.py`)**:
   - Modelos `Docente` y `Estudiante` con sus respectivos atributos.
   - Tabla pivote explícita `Asignacion` para manejar la relación de muchos a muchos entre Docentes y Estudiantes.

2. **Formularios y Validaciones (`forms.py`)**:
   - `EstudianteForm` (ModelForm) con validación mediante expresiones regulares para verificar que el correo institucional termine en `@universidad.edu.pe`.
   - `AsignacionForm` (Form) con listas desplegables y validación cruzada para impedir asignaciones a docentes inactivos.
   - Limpieza y sanitización de nombres (`strip()` y `lower()`).

3. **Panel de Administración (`admin.py`)**:
   - Vistas de lista personalizadas con `list_display`, `list_filter` y `search_fields`.
   - Campo calculado (`@admin.display`) para contar dinámicamente los estudiantes asignados a un docente.
   - Acción masiva personalizada (`admin.action`) para promover a múltiples estudiantes al siguiente semestre.

4. **Vistas, Seguridad y Sesiones (`views.py`)**:
   - Controladores protegidos con `@login_required`.
   - Uso de `request.session` para almacenar y mostrar el nombre del último estudiante registrado.

5. **Middleware Personalizado (`middleware.py`)**:
   - Implementación de un middleware (`TiempoEjecucionMiddleware`) que intercepta peticiones e imprime en consola el tiempo exacto que demoró la vista en responder (Ciclo LIFO).

6. **Interfaz Web (Templates)**:
   - Formularios estilizados para el registro de estudiantes y creación de asignaciones.

## Requisitos y Ejecución
1. Navegar a la raíz del proyecto.
2. Iniciar el servidor local:
   ```bash
   python manage.py runserver 8080
   ```
3. Acceder al panel en `http://127.0.0.1:8080/admin/`.
