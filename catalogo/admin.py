from django.contrib import admin
from .models import AfiliadoGimnasio

@admin.register(AfiliadoGimnasio)
class AfiliadoGimnasioAdmin(admin.ModelAdmin):
    # Columnas que se verán en la tabla del panel
    list_display = (
        'documento_identidad', 
        'nombres_completos', 
        'plan_suscripcion', 
        'fecha_vencimiento', 
        'valor_mensualidad', 
        'entrenador_asignado', 
        'estado_activo'
    )
    # Filtros laterales rápidos
    list_filter = ('plan_suscripcion', 'estado_activo', 'entrenador_asignado')
    # Barra de búsqueda por cédula o nombre
    search_fields = ('documento_identidad', 'nombres_completos', 'entrenador_asignado')