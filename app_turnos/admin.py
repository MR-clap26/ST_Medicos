from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    EstadoTurno,
    Rol,
    Especialidad,
    Especialista,
    Paciente,
    Turno,
    AgendaDisponibilidad,
    Agenda,
    Configuracion,
    AuditoriaTurno,
    HistorialMedico,
    Usuario,
)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    model = Usuario

    fieldsets = UserAdmin.fieldsets + (
        (
            "Información Médica Adicional",
            {
                "fields": (
                    "nombre",
                    "rut",
                    "telefono",
                    "fecha_nacimiento",
                    "rol",
                    "habilitado",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Información Médica Adicional",
            {
                "fields": (
                    "email",
                    "nombre",
                    "rut",
                    "telefono",
                    "fecha_nacimiento",
                    "rol",
                    "habilitado",
                )
            },
        ),
    )

    list_display = ("username", "email", "nombre", "rut", "rol", "habilitado", "is_staff")
    list_filter = ("rol", "habilitado", "is_staff", "is_superuser", "is_active")
    search_fields = ("username", "nombre", "rut", "email")


admin.site.register(EstadoTurno)
admin.site.register(Rol)
admin.site.register(Especialidad)
admin.site.register(Especialista)
admin.site.register(Paciente)
admin.site.register(Turno)
admin.site.register(AgendaDisponibilidad)
admin.site.register(Agenda)
admin.site.register(Configuracion)
admin.site.register(AuditoriaTurno)
admin.site.register(HistorialMedico)