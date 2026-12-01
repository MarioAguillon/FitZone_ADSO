from django.http import JsonResponse, HttpResponse
from .models import AfiliadoGimnasio

def inicio_gimnasio(request):
    html = """
    <div style="font-family: Arial, sans-serif; text-align: center; padding: 50px; background-color: #f8fafc; min-height: 80vh;">
        <h1 style="color: #1e3a8a;">🏋️‍♂️ FitZone_ADSO - Plataforma de Gestión de Gimnasio</h1>
        <p style="font-size: 18px; color: #475569;">
            Arquitectura Multi-Contenedor (Django + MySQL 8.4 + phpMyAdmin) con Docker Compose.
        </p>
        <div style="margin-top: 30px;">
            <a href="/api/afiliados/" style="background-color: #2563eb; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; margin-right: 15px;">
                Ver Afiliados JSON (API REST)
            </a>
            <a href="/admin/" style="background-color: #0f172a; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold;">
                Panel Administrativo Django
            </a>
        </div>
        <p style="margin-top: 40px; color: #94a3b8; font-size: 14px;">Aprendiz: Mario Davis | GAES 6 - ADSO</p>
    </div>
    """
    return HttpResponse(html)

def lista_afiliados(request):
    afiliados = list(AfiliadoGimnasio.objects.values(
        'id',
        'documento_identidad',
        'nombres_completos',
        'fecha_nacimiento',
        'telefono_emergencia',
        'plan_suscripcion',
        'fecha_inicio',
        'fecha_vencimiento',
        'valor_mensualidad',
        'entrenador_asignado',
        'estado_activo'
    ))
    return JsonResponse({
        "plataforma": "FitZone_ADSO - Gimnasio y Membresías",
        "motor_bd": "MySQL 8.4 Contenerizado",
        "total_afiliados": len(afiliados),
        "afiliados": afiliados
    }, json_dumps_params={'ensure_ascii': False, 'indent': 2})