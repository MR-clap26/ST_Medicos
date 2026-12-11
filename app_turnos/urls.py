from django.urls import include, path
from rest_framework import routers
from . import views

enrutador = routers.DefaultRouter()

enrutador.register(r'roles', views.RolViewSet)
enrutador.register(r'usuarios', views.UsuarioViewSet)
enrutador.register(r'especialidades', views.EspecialidadViewSet)
enrutador.register(r'especialistas', views.EspecialistaViewSet)
enrutador.register(r'pacientes', views.PacienteViewSet)
enrutador.register(r'configuraciones', views.ConfiguracionViewSet)
enrutador.register(r'agenda-disponibilidad', views.AgendaDisponibilidadViewSet)
enrutador.register(r'agendas', views.AgendaViewSet)
enrutador.register(r'estados-turno', views.EstadoTurnoViewSet)
enrutador.register(r'turnos', views.TurnoViewSet)
enrutador.register(r'historiales-medicos', views.HistorialMedicoViewSet)
enrutador.register(r'auditorias-turno', views.AuditoriaTurnoViewSet)

urlpatterns = [
    path('', include(enrutador.urls)),

    # Registro de usuario
    path('registro/', views.RegistroUsuario.as_view(), name='registro'),

    # Grupos y Permisos
    path('grupos/listado_grupos', views.ListadoGrupos.as_view(), name='listado_grupos'),
    path('grupos/crear_grupo', views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupos/<int:pk>/editar_grupo', views.ActualizarGrupo.as_view(), name='editar_grupo'),
    path('grupos/<int:pk>/detalle_grupo', views.DetalleGrupo.as_view(), name='detalle_grupo'),
    path('grupos/<int:pk>/eliminar_grupo', views.EliminarGrupo.as_view(), name='eliminar_grupo'),

    # Turnos
    path('turnos/listado_turnos', views.ListadoTurnos.as_view(), name='listado_turnos'),
    path('turnos/crear_turno', views.CrearTurno.as_view(), name='crear_turno'),
    path('turnos/<int:pk>/editar_turno', views.ActualizarTurno.as_view(), name='editar_turno'),
    path('turnos/<int:pk>/detalle_turno', views.DetalleTurno.as_view(), name='detalle_turno'),
    path('turnos/<int:pk>/deshabilitar_turno', views.CambiarEstadoTurno.as_view(), name='deshabilitar_turno'),

    # Agendas
    path('agendas/listado_agendas', views.ListadoAgendas.as_view(), name='listado_agendas'),
    path('agendas/crear_agenda', views.CrearAgenda.as_view(), name='crear_agenda'),
    path('agendas/<int:pk>/editar_agenda', views.ActualizarAgenda.as_view(), name='editar_agenda'),
    path('agendas/<int:pk>/detalle_agenda', views.DetalleAgenda.as_view(), name='detalle_agenda'),
    path('agendas/<int:pk>/deshabilitar_agenda', views.CambiarEstadoAgenda.as_view(), name='deshabilitar_agenda'),

    # Configuraciones de Agenda
    path('configuraciones/listado_configuraciones', views.ListadoConfiguraciones.as_view(), name='listado_configuraciones'),
    path('configuraciones/crear_configuracion', views.CrearConfiguracion.as_view(), name='crear_configuracion'),
    path('configuraciones/<int:pk>/editar_configuracion', views.ActualizarConfiguracion.as_view(), name='editar_configuracion'),
    path('configuraciones/<int:pk>/detalle_configuracion', views.DetalleConfiguracion.as_view(), name='detalle_configuracion'),
    path('configuraciones/<int:pk>/deshabilitar_configuracion', views.CambiarEstadoConfiguracion.as_view(), name='deshabilitar_configuracion'),

    # Auditorías de Turno
    path('auditorias-turno/listado_auditorias_turno', views.ListadoAuditoriasTurno.as_view(), name='listado_auditorias_turno'),
    path('auditorias-turno/crear_auditoria_turno', views.CrearAuditoriaTurno.as_view(), name='crear_auditoria_turno'),
    path('auditorias-turno/<int:pk>/editar_auditoria_turno', views.ActualizarAuditoriaTurno.as_view(), name='editar_auditoria_turno'),
    path('auditorias-turno/<int:pk>/detalle_auditoria_turno', views.DetalleAuditoriaTurno.as_view(), name='detalle_auditoria_turno'),
    path('auditorias-turno/<int:pk>/deshabilitar_auditoria_turno', views.CambiarEstadoAuditoriaTurno.as_view(), name='deshabilitar_auditoria_turno'),

    # Pacientes
    path('pacientes/listado_pacientes', views.ListadoPacientes.as_view(), name='listado_pacientes'),
    path('pacientes/crear_paciente', views.CrearPaciente.as_view(), name='crear_paciente'),
    path('pacientes/<int:pk>/editar_paciente', views.ActualizarPaciente.as_view(), name='editar_paciente'),
    path('pacientes/<int:pk>/detalle_paciente', views.DetallePaciente.as_view(), name='detalle_paciente'),
    path('pacientes/<int:pk>/deshabilitar_paciente', views.CambiarEstadoPaciente.as_view(), name='deshabilitar_paciente'),

    # Especialistas
    path('especialistas/listado_especialistas', views.ListadoEspecialistas.as_view(), name='listado_especialistas'),
    path('especialistas/crear_especialista', views.CrearEspecialista.as_view(), name='crear_especialista'),
    path('especialistas/<int:pk>/editar_especialista', views.ActualizarEspecialista.as_view(), name='editar_especialista'),
    path('especialistas/<int:pk>/detalle_especialista', views.DetalleEspecialista.as_view(), name='detalle_especialista'),
    path('especialistas/<int:pk>/deshabilitar_especialista', views.CambiarEstadoEspecialista.as_view(), name='deshabilitar_especialista'),

    # Historiales Médicos
    path('historiales-medicos/listado_historiales_medicos', views.ListadoHistorialesMedicos.as_view(), name='listado_historiales_medicos'),
    path('historiales-medicos/crear_historial_medico', views.CrearHistorialMedico.as_view(), name='crear_historial_medico'),
    path('historiales-medicos/<int:pk>/editar_historial_medico', views.ActualizarHistorialMedico.as_view(), name='editar_historial_medico'),
    path('historiales-medicos/<int:pk>/detalle_historial_medico', views.DetalleHistorialMedico.as_view(), name='detalle_historial_medico'),
    path('historiales-medicos/<int:pk>/deshabilitar_historial_medico', views.CambiarEstadoHistorialMedico.as_view(), name='deshabilitar_historial_medico'),

    # Usuarios
    path('usuarios/listado_usuarios', views.ListadoUsuarios.as_view(), name='listado_usuarios'),
    path('usuarios/crear_usuario', views.CrearUsuario.as_view(), name='crear_usuario'),
    path('usuarios/<int:pk>/editar_usuario', views.ActualizarUsuario.as_view(), name='editar_usuario'),
    path('usuarios/<int:pk>/detalle_usuario', views.DetalleUsuario.as_view(), name='detalle_usuario'),
    path('usuarios/<int:pk>/deshabilitar_usuario', views.CambiarEstadoUsuario.as_view(), name='deshabilitar_usuario'),

    # Roles
    path('roles/listado_roles', views.ListadoRoles.as_view(), name='listado_roles'),
    path('roles/crear_rol', views.CrearRol.as_view(), name='crear_rol'),
    path('roles/<int:pk>/editar_rol', views.ActualizarRol.as_view(), name='editar_rol'),
    path('roles/<int:pk>/detalle_rol', views.DetalleRol.as_view(), name='detalle_rol'),
    path('roles/<int:pk>/deshabilitar_rol', views.CambiarEstadoRol.as_view(), name='deshabilitar_rol'),

    # Especialidades
    path('especialidades/listado_especialidades', views.ListadoEspecialidades.as_view(), name='listado_especialidades'),
    path('especialidades/crear_especialidad', views.CrearEspecialidad.as_view(), name='crear_especialidad'),
    path('especialidades/<int:pk>/editar_especialidad', views.ActualizarEspecialidad.as_view(), name='editar_especialidad'),
    path('especialidades/<int:pk>/detalle_especialidad', views.DetalleEspecialidad.as_view(), name='detalle_especialidad'),
    path('especialidades/<int:pk>/deshabilitar_especialidad', views.CambiarEstadoEspecialidad.as_view(), name='deshabilitar_especialidad'),

    # Estados de Turno
    path('estados-turno/listado_estados_turno', views.ListadoEstadosTurno.as_view(), name='listado_estados_turno'),
    path('estados-turno/crear_estado_turno', views.CrearEstadoTurno.as_view(), name='crear_estado_turno'),
    path('estados-turno/<int:pk>/editar_estado_turno', views.ActualizarEstadoTurno.as_view(), name='editar_estado_turno'),
    path('estados-turno/<int:pk>/detalle_estado_turno', views.DetalleEstadoTurno.as_view(), name='detalle_estado_turno'),
    path('estados-turno/<int:pk>/deshabilitar_estado_turno', views.CambiarEstadoEstadoTurno.as_view(), name='deshabilitar_estado_turno'),

    # Disponibilidades de Agenda
    path('disponibilidades-agenda/listado_disponibilidades_agenda', views.ListadoDisponibilidadesAgenda.as_view(), name='listado_disponibilidades_agenda'),
    path('disponibilidades-agenda/crear_disponibilidad_agenda', views.CrearDisponibilidadAgenda.as_view(), name='crear_disponibilidad_agenda'),
    path('disponibilidades-agenda/<int:pk>/editar_disponibilidad_agenda', views.ActualizarDisponibilidadAgenda.as_view(), name='editar_disponibilidad_agenda'),
    path('disponibilidades-agenda/<int:pk>/detalle_disponibilidad_agenda', views.DetalleDisponibilidadAgenda.as_view(), name='detalle_disponibilidad_agenda'),
    path('disponibilidades-agenda/<int:pk>/deshabilitar_disponibilidad_agenda', views.CambiarEstadoDisponibilidadAgenda.as_view(), name='deshabilitar_disponibilidad_agenda'),
]