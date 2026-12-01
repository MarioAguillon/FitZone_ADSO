from django.db import models

class AfiliadoGimnasio(models.Model):
    # Opciones para el plan de suscripción
    PLANES_CHOICES = [
        ('Mensual', 'Mensual'),
        ('Trimestral', 'Trimestral'),
        ('Semestral', 'Semestral'),
        ('Anual', 'Anual'),
    ]

    # 1. documento_identidad (CharField, 20, único)
    documento_identidad = models.CharField(max_length=20, unique=True, verbose_name="Documento de Identidad")
    
    # 2. nombres_completos (CharField, 150)
    nombres_completos = models.CharField(max_length=150, verbose_name="Nombres Completos")
    
    # 3. fecha_nacimiento (DateField)
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    
    # 4. telefono_emergencia (CharField, 20)
    telefono_emergencia = models.CharField(max_length=20, verbose_name="Teléfono de Emergencia")
    
    # 5. plan_suscripcion (CharField: Mensual, Trimestral, Semestral, Anual)
    plan_suscripcion = models.CharField(max_length=20, choices=PLANES_CHOICES, default='Mensual', verbose_name="Plan de Suscripción")
    
    # 6. fecha_inicio (DateField)
    fecha_inicio = models.DateField(verbose_name="Fecha de Inicio")
    
    # 7. fecha_vencimiento (DateField)
    fecha_vencimiento = models.DateField(verbose_name="Fecha de Vencimiento")
    
    # 8. valor_mensualidad (DecimalField, max_digits=10, decimal_places=2)
    valor_mensualidad = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor Mensualidad ($)")
    
    # 9. entrenador_asignado (CharField, 100)
    entrenador_asignado = models.CharField(max_length=100, verbose_name="Entrenador Asignado")
    
    # 10. estado_activo (BooleanField, default=True)
    estado_activo = models.BooleanField(default=True, verbose_name="Estado Activo")

    class Meta:
        verbose_name = "Afiliado de Gimnasio"
        verbose_name_plural = "Afiliados de Gimnasio"

    def __str__(self):
        return f"{self.documento_identidad} - {self.nombres_completos} ({self.plan_suscripcion})"

        # prueba automatica jenkins