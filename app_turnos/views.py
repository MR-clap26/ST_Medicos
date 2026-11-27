from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.urls import reverse_lazy
from rest_framework import viewsets

from .models import (
    Usuario,
    Rol,
    Especialidad,
    Especialista,
    Paciente,
    Configuracion,
    AgendaDisponibilidad,
    Agenda,
    EstadoTurno,
    Turno,
    HistorialMedico,
    AuditoriaTurno
)

from .serializer import (
    UsuarioSerializer,
    RolSerializer,
    EspecialidadSerializer,
    EspecialistaSerializer,
    PacienteSerializer,
    ConfiguracionSerializer,
    AgendaDisponibilidadSerializer,
    AgendaSerializer,
    EstadoTurnoSerializer,
    TurnoSerializer,
    HistorialMedicoSerializer,
    AuditoriaTurnoSerializer
)

from . import forms as fo


# ==========================================
# VIEWSETS (API REST)
# ==========================================
class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class EspecialidadViewSet(viewsets.ModelViewSet):
    queryset = Especialidad.objects.all()
    serializer_class = EspecialidadSerializer


class EspecialistaViewSet(viewsets.ModelViewSet):
    queryset = Especialista.objects.all()
    serializer_class = EspecialistaSerializer


class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer


class ConfiguracionViewSet(viewsets.ModelViewSet):
    queryset = Configuracion.objects.all()
    serializer_class = ConfiguracionSerializer


class AgendaDisponibilidadViewSet(viewsets.ModelViewSet):
    queryset = AgendaDisponibilidad.objects.all()
    serializer_class = AgendaDisponibilidadSerializer


class AgendaViewSet(viewsets.ModelViewSet):
    queryset = Agenda.objects.all()
    serializer_class = AgendaSerializer


class EstadoTurnoViewSet(viewsets.ModelViewSet):
    queryset = EstadoTurno.objects.all()
    serializer_class = EstadoTurnoSerializer


class TurnoViewSet(viewsets.ModelViewSet):
    queryset = Turno.objects.all()
    serializer_class = TurnoSerializer


class HistorialMedicoViewSet(viewsets.ModelViewSet):
    queryset = HistorialMedico.objects.all()
    serializer_class = HistorialMedicoSerializer


class AuditoriaTurnoViewSet(viewsets.ModelViewSet):
    queryset = AuditoriaTurno.objects.all()
    serializer_class = AuditoriaTurnoSerializer


# ==========================================
# VISTAS GENERALES
# ==========================================
def Bienvenida(request):
    return render(request, 'bienvenida.html')


def Home(request):
    return render(request, 'index.html')


def Error_404(request, exception):
    return render(request, '404.html', status=404)


# ==========================================
# 1. TURNOS
# ==========================================
class ListadoTurnos(ListView):
    model = Turno
    template_name = 'Turno/lista.html'


class CrearTurno(CreateView):
    form_class = fo.FormularioTurno
    model = Turno
    success_url = reverse_lazy('listado_turnos')
    template_name = 'Turno/crear.html'


class ActualizarTurno(UpdateView):
    form_class = fo.FormularioTurno
    model = Turno
    success_url = reverse_lazy('listado_turnos')
    template_name = 'Turno/editar.html'


class DetalleTurno(DetailView):
    model = Turno
    template_name = 'Turno/detalle.html'


class CambiarEstadoTurno(UpdateView):
    form_class = fo.FormularioCambiarEstadoTurno
    model = Turno

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 2. AGENDAS
# ==========================================
class ListadoAgendas(ListView):
    model = Agenda
    template_name = 'Agenda/lista.html'


class CrearAgenda(CreateView):
    form_class = fo.FormularioAgenda
    model = Agenda
    success_url = reverse_lazy('listado_agendas')
    template_name = 'Agenda/crear.html'


class ActualizarAgenda(UpdateView):
    form_class = fo.FormularioAgenda
    model = Agenda
    success_url = reverse_lazy('listado_agendas')
    template_name = 'Agenda/editar.html'


class DetalleAgenda(DetailView):
    model = Agenda
    template_name = 'Agenda/detalle.html'


class CambiarEstadoAgenda(UpdateView):
    form_class = fo.FormularioCambiarEstadoAgenda
    model = Agenda

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 3. CONFIGURACIONES DE AGENDA
# ==========================================
class ListadoConfiguraciones(ListView):
    model = Configuracion
    template_name = 'Configuracion/lista.html'


class CrearConfiguracion(CreateView):
    form_class = fo.FormularioConfiguracion
    model = Configuracion
    success_url = reverse_lazy('listado_configuraciones')
    template_name = 'Configuracion/crear.html'


class ActualizarConfiguracion(UpdateView):
    form_class = fo.FormularioConfiguracion
    model = Configuracion
    success_url = reverse_lazy('listado_configuraciones')
    template_name = 'Configuracion/editar.html'


class DetalleConfiguracion(DetailView):
    model = Configuracion
    template_name = 'Configuracion/detalle.html'


class CambiarEstadoConfiguracion(UpdateView):
    form_class = fo.FormularioCambiarEstadoConfiguracion
    model = Configuracion

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 4. AUDITORÍAS DE TURNO
# ==========================================
class ListadoAuditoriasTurno(ListView):
    model = AuditoriaTurno
    template_name = 'AuditoriaTurno/lista.html'


class CrearAuditoriaTurno(CreateView):
    form_class = fo.FormularioAuditoriaTurno
    model = AuditoriaTurno
    success_url = reverse_lazy('listado_auditorias_turno')
    template_name = 'AuditoriaTurno/crear.html'


class ActualizarAuditoriaTurno(UpdateView):
    form_class = fo.FormularioAuditoriaTurno
    model = AuditoriaTurno
    success_url = reverse_lazy('listado_auditorias_turno')
    template_name = 'AuditoriaTurno/editar.html'


class DetalleAuditoriaTurno(DetailView):
    model = AuditoriaTurno
    template_name = 'AuditoriaTurno/detalle.html'


class CambiarEstadoAuditoriaTurno(UpdateView):
    form_class = fo.FormularioCambiarEstadoAuditoriaTurno
    model = AuditoriaTurno

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 5. PACIENTES
# ==========================================
class ListadoPacientes(ListView):
    model = Paciente
    template_name = 'Paciente/lista.html'


class CrearPaciente(CreateView):
    form_class = fo.FormularioPaciente
    model = Paciente
    success_url = reverse_lazy('listado_pacientes')
    template_name = 'Paciente/crear.html'


class ActualizarPaciente(UpdateView):
    form_class = fo.FormularioPaciente
    model = Paciente
    success_url = reverse_lazy('listado_pacientes')
    template_name = 'Paciente/editar.html'


class DetallePaciente(DetailView):
    model = Paciente
    template_name = 'Paciente/detalle.html'


class CambiarEstadoPaciente(UpdateView):
    form_class = fo.FormularioCambiarEstadoPaciente
    model = Paciente

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 6. ESPECIALISTAS
# ==========================================
class ListadoEspecialistas(ListView):
    model = Especialista
    template_name = 'Especialista/lista.html'


class CrearEspecialista(CreateView):
    form_class = fo.FormularioEspecialista
    model = Especialista
    success_url = reverse_lazy('listado_especialistas')
    template_name = 'Especialista/crear.html'


class ActualizarEspecialista(UpdateView):
    form_class = fo.FormularioEspecialista
    model = Especialista
    success_url = reverse_lazy('listado_especialistas')
    template_name = 'Especialista/editar.html'


class DetalleEspecialista(DetailView):
    model = Especialista
    template_name = 'Especialista/detalle.html'


class CambiarEstadoEspecialista(UpdateView):
    form_class = fo.FormularioCambiarEstadoEspecialista
    model = Especialista

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 7. HISTORIALES MÉDICOS
# ==========================================
class ListadoHistorialesMedicos(ListView):
    model = HistorialMedico
    template_name = 'HistorialMedico/lista.html'


class CrearHistorialMedico(CreateView):
    form_class = fo.FormularioHistorialMedico
    model = HistorialMedico
    success_url = reverse_lazy('listado_historiales_medicos')
    template_name = 'HistorialMedico/crear.html'

class ActualizarHistorialMedico(UpdateView):
    form_class = fo.FormularioHistorialMedico
    model = HistorialMedico
    success_url = reverse_lazy('listado_historiales_medicos')
    template_name = 'HistorialMedico/editar.html'


class DetalleHistorialMedico(DetailView):
    model = HistorialMedico
    template_name = 'HistorialMedico/detalle.html'


class CambiarEstadoHistorialMedico(UpdateView):
    form_class = fo.FormularioCambiarEstadoHistorialMedico
    model = HistorialMedico

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 8. USUARIOS (Usuario)
# ==========================================
class ListadoUsuarios(ListView):
    model = Usuario
    template_name = 'Usuario/lista.html'


class CrearUsuario(CreateView):
    form_class = fo.FormularioUsuario
    model = Usuario
    success_url = reverse_lazy('listado_usuarios')
    template_name = 'Usuario/crear.html'


class ActualizarUsuario(UpdateView):
    form_class = fo.FormularioUsuario
    model = Usuario
    success_url = reverse_lazy('listado_usuarios')
    template_name = 'Usuario/editar.html'


class DetalleUsuario(DetailView):
    model = Usuario
    template_name = 'Usuario/detalle.html'


class CambiarEstadoUsuario(UpdateView):
    form_class = fo.FormularioCambiarEstadoUsuario
    model = Usuario

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 9. ROLES
# ==========================================
class ListadoRoles(ListView):
    model = Rol
    template_name = 'Rol/lista.html'


class CrearRol(CreateView):
    form_class = fo.FormularioRol
    model = Rol
    success_url = reverse_lazy('listado_roles')
    template_name = 'Rol/crear.html'


class ActualizarRol(UpdateView):
    form_class = fo.FormularioRol
    model = Rol
    success_url = reverse_lazy('listado_roles')
    template_name = 'Rol/editar.html'


class DetalleRol(DetailView):
    model = Rol
    template_name = 'Rol/detalle.html'


class CambiarEstadoRol(UpdateView):
    form_class = fo.FormularioCambiarEstadoRol
    model = Rol

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 10. ESPECIALIDADES
# ==========================================
class ListadoEspecialidades(ListView):
    model = Especialidad
    template_name = 'Especialidad/lista.html'


class CrearEspecialidad(CreateView):
    form_class = fo.FormularioEspecialidad
    model = Especialidad
    success_url = reverse_lazy('listado_especialidades')
    template_name = 'Especialidad/crear.html'


class ActualizarEspecialidad(UpdateView):
    form_class = fo.FormularioEspecialidad
    model = Especialidad
    success_url = reverse_lazy('listado_especialidades')
    template_name = 'Especialidad/editar.html'


class DetalleEspecialidad(DetailView):
    model = Especialidad
    template_name = 'Especialidad/detalle.html'


class CambiarEstadoEspecialidad(UpdateView):
    form_class = fo.FormularioCambiarEstadoEspecialidad
    model = Especialidad

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 11. ESTADOS DE TURNO
# ==========================================
class ListadoEstadosTurno(ListView):
    model = EstadoTurno
    template_name = 'EstadoTurno/lista.html'


class CrearEstadoTurno(CreateView):
    form_class = fo.FormularioEstadoTurno
    model = EstadoTurno
    success_url = reverse_lazy('listado_estados_turno')
    template_name = 'EstadoTurno/crear.html'


class ActualizarEstadoTurno(UpdateView):
    form_class = fo.FormularioEstadoTurno
    model = EstadoTurno
    success_url = reverse_lazy('listado_estados_turno')
    template_name = 'EstadoTurno/editar.html'


class DetalleEstadoTurno(DetailView):
    model = EstadoTurno
    template_name = 'EstadoTurno/detalle.html'


class CambiarEstadoEstadoTurno(UpdateView):
    form_class = fo.FormularioCambiarEstadoEstadoTurno
    model = EstadoTurno

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# 12. DISPONIBILIDADES DE AGENDA
# ==========================================
class ListadoDisponibilidadesAgenda(ListView):
    model = AgendaDisponibilidad
    template_name = 'Disponibilidad/lista.html'


class CrearDisponibilidadAgenda(CreateView):
    form_class = fo.FormularioAgendaDisponibilidad
    model = AgendaDisponibilidad
    success_url = reverse_lazy('listado_disponibilidades_agenda')
    template_name = 'Disponibilidad/crear.html'


class ActualizarDisponibilidadAgenda(UpdateView):
    form_class = fo.FormularioAgendaDisponibilidad
    model = AgendaDisponibilidad
    success_url = reverse_lazy('listado_disponibilidades_agenda')
    template_name = 'Disponibilidad/editar.html'


class DetalleDisponibilidadAgenda(DetailView):
    model = AgendaDisponibilidad
    template_name = 'Disponibilidad/detalle.html'


class CambiarEstadoDisponibilidadAgenda(UpdateView):
    form_class = fo.FormularioCambiarEstadoAgendaDisponibilidad
    model = AgendaDisponibilidad

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))