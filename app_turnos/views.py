from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView
from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated

from . import forms as fo
from .models import (
    Agenda,
    AgendaDisponibilidad,
    AuditoriaTurno,
    Configuracion,
    Especialidad,
    Especialista,
    EstadoTurno,
    HistorialMedico,
    Paciente,
    Rol,
    Turno,
    Usuario,
)
from .serializer import (
    AgendaDisponibilidadSerializer,
    AgendaSerializer,
    AuditoriaTurnoSerializer,
    ConfiguracionSerializer,
    EspecialidadSerializer,
    EspecialistaSerializer,
    EstadoTurnoSerializer,
    HistorialMedicoSerializer,
    PacienteSerializer,
    RolSerializer,
    TurnoSerializer,
    UsuarioSerializer,
)


class CambiarEstadoAjaxMixin:
    def form_valid(self, form):
        self.object = form.save()
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'ok': True, 'habilitado': self.object.habilitado})
        return redirect(self.request.META.get('HTTP_REFERER', '/'))

    def form_invalid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'ok': False, 'errors': form.errors}, status=400)
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# ==========================================
# VIEWSETS (API REST)
# ==========================================
class BaseApiViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated, DjangoModelPermissions]


class RolViewSet(BaseApiViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class UsuarioViewSet(BaseApiViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class EspecialidadViewSet(BaseApiViewSet):
    queryset = Especialidad.objects.all()
    serializer_class = EspecialidadSerializer


class EspecialistaViewSet(BaseApiViewSet):
    queryset = Especialista.objects.all()
    serializer_class = EspecialistaSerializer


class PacienteViewSet(BaseApiViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer


class ConfiguracionViewSet(BaseApiViewSet):
    queryset = Configuracion.objects.all()
    serializer_class = ConfiguracionSerializer


class AgendaDisponibilidadViewSet(BaseApiViewSet):
    queryset = AgendaDisponibilidad.objects.all()
    serializer_class = AgendaDisponibilidadSerializer


class AgendaViewSet(BaseApiViewSet):
    queryset = Agenda.objects.all()
    serializer_class = AgendaSerializer


class EstadoTurnoViewSet(BaseApiViewSet):
    queryset = EstadoTurno.objects.all()
    serializer_class = EstadoTurnoSerializer


class TurnoViewSet(BaseApiViewSet):
    queryset = Turno.objects.all()
    serializer_class = TurnoSerializer


class HistorialMedicoViewSet(BaseApiViewSet):
    queryset = HistorialMedico.objects.all()
    serializer_class = HistorialMedicoSerializer


class AuditoriaTurnoViewSet(BaseApiViewSet):
    queryset = AuditoriaTurno.objects.all()
    serializer_class = AuditoriaTurnoSerializer


# ==========================================
# AUTENTICACIÓN Y VISTAS GENERALES
# ==========================================
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registro Exitoso. ¡Bienvenido!')
            return redirect('bienvenida')
        messages.error(
            request,
            'No ha sido posible Registrarlo. Por favor revise el formulario por errores.',
        )
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def Bienvenida(request):
    request.session['mensaje_bienvenida'] = '¡Bienvenido!'
    mensaje_bienvenida = request.session.pop('mensaje_bienvenida', None)
    return render(request, 'bienvenida.html', {'message': mensaje_bienvenida})


@login_required
def Home(request):
    return render(request, 'index.html')


def Error_403(request, exception):
    return render(request, '403.html', status=403)


def Error_404(request, exception):
    return render(request, '404.html', status=404)


# ==========================================
# GRUPOS Y PERMISOS
# ==========================================
class GrupoBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group
    form_class = fo.FormularioGrupo
    success_url = reverse_lazy('listado_grupos')


class ListadoGrupos(GrupoBaseMixin, ListView):
    permission_required = 'auth.view_group'
    template_name = 'Grupo/Lista.html'


class CrearGrupo(GrupoBaseMixin, CreateView):
    permission_required = 'auth.add_group'
    template_name = 'Grupo/formulario_grupo.html'


class ActualizarGrupo(GrupoBaseMixin, UpdateView):
    permission_required = 'auth.change_group'
    template_name = 'Grupo/formulario_grupo.html'


# ==========================================
# 1. TURNOS
# ==========================================
class ListadoTurnos(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_turno'
    model = Turno
    template_name = 'Turno/Lista.html'


class CrearTurno(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_turno'
    form_class = fo.FormularioTurno
    model = Turno
    success_url = reverse_lazy('listado_turnos')
    template_name = 'Turno/Crear.html'


class ActualizarTurno(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_turno'
    form_class = fo.FormularioTurno
    model = Turno
    success_url = reverse_lazy('listado_turnos')
    template_name = 'Turno/Editar.html'


class DetalleTurno(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_turno'
    model = Turno
    template_name = 'Turno/Detalle.html'


class CambiarEstadoTurno(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_turno'
    form_class = fo.FormularioCambiarEstadoTurno
    model = Turno


# ==========================================
# 2. AGENDAS
# ==========================================
class ListadoAgendas(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_agenda'
    model = Agenda
    template_name = 'Agenda/Lista.html'


class CrearAgenda(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_agenda'
    form_class = fo.FormularioAgenda
    model = Agenda
    success_url = reverse_lazy('listado_agendas')
    template_name = 'Agenda/Crear.html'


class ActualizarAgenda(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_agenda'
    form_class = fo.FormularioAgenda
    model = Agenda
    success_url = reverse_lazy('listado_agendas')
    template_name = 'Agenda/Editar.html'


class DetalleAgenda(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_agenda'
    model = Agenda
    template_name = 'Agenda/Detalle.html'


class CambiarEstadoAgenda(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_agenda'
    form_class = fo.FormularioCambiarEstadoAgenda
    model = Agenda


# ==========================================
# 3. CONFIGURACIONES DE AGENDA
# ==========================================
class ListadoConfiguraciones(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_configuracion'
    model = Configuracion
    template_name = 'Configuracion/Lista.html'


class CrearConfiguracion(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_configuracion'
    form_class = fo.FormularioConfiguracion
    model = Configuracion
    success_url = reverse_lazy('listado_configuraciones')
    template_name = 'Configuracion/Crear.html'


class ActualizarConfiguracion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_configuracion'
    form_class = fo.FormularioConfiguracion
    model = Configuracion
    success_url = reverse_lazy('listado_configuraciones')
    template_name = 'Configuracion/Editar.html'


class DetalleConfiguracion(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_configuracion'
    model = Configuracion
    template_name = 'Configuracion/Detalle.html'


class CambiarEstadoConfiguracion(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_configuracion'
    form_class = fo.FormularioCambiarEstadoConfiguracion
    model = Configuracion


# ==========================================
# 4. AUDITORÍAS DE TURNO
# ==========================================
class ListadoAuditoriasTurno(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_auditoriaturno'
    model = AuditoriaTurno
    template_name = 'AuditoriaTurno/Lista.html'


class CrearAuditoriaTurno(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_auditoriaturno'
    form_class = fo.FormularioAuditoriaTurno
    model = AuditoriaTurno
    success_url = reverse_lazy('listado_auditorias_turno')
    template_name = 'AuditoriaTurno/Crear.html'


class ActualizarAuditoriaTurno(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_auditoriaturno'
    form_class = fo.FormularioAuditoriaTurno
    model = AuditoriaTurno
    success_url = reverse_lazy('listado_auditorias_turno')
    template_name = 'AuditoriaTurno/Editar.html'


class DetalleAuditoriaTurno(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_auditoriaturno'
    model = AuditoriaTurno
    template_name = 'AuditoriaTurno/Detalle.html'


class CambiarEstadoAuditoriaTurno(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_auditoriaturno'
    form_class = fo.FormularioCambiarEstadoAuditoriaTurno
    model = AuditoriaTurno


# ==========================================
# 5. PACIENTES
# ==========================================
class ListadoPacientes(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_paciente'
    model = Paciente
    template_name = 'Paciente/Lista.html'


class CrearPaciente(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_paciente'
    form_class = fo.FormularioPaciente
    model = Paciente
    success_url = reverse_lazy('listado_pacientes')
    template_name = 'Paciente/Crear.html'


class ActualizarPaciente(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_paciente'
    form_class = fo.FormularioPaciente
    model = Paciente
    success_url = reverse_lazy('listado_pacientes')
    template_name = 'Paciente/Editar.html'


class DetallePaciente(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_paciente'
    model = Paciente
    template_name = 'Paciente/Detalle.html'


class CambiarEstadoPaciente(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_paciente'
    form_class = fo.FormularioCambiarEstadoPaciente
    model = Paciente


# ==========================================
# 6. ESPECIALISTAS
# ==========================================
class ListadoEspecialistas(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_especialista'
    model = Especialista
    template_name = 'Especialista/Lista.html'


class CrearEspecialista(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_especialista'
    form_class = fo.FormularioEspecialista
    model = Especialista
    success_url = reverse_lazy('listado_especialistas')
    template_name = 'Especialista/Crear.html'


class ActualizarEspecialista(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_especialista'
    form_class = fo.FormularioEspecialista
    model = Especialista
    success_url = reverse_lazy('listado_especialistas')
    template_name = 'Especialista/Editar.html'


class DetalleEspecialista(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_especialista'
    model = Especialista
    template_name = 'Especialista/Detalle.html'


class CambiarEstadoEspecialista(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_especialista'
    form_class = fo.FormularioCambiarEstadoEspecialista
    model = Especialista


# ==========================================
# 7. HISTORIALES MÉDICOS
# ==========================================
class ListadoHistorialesMedicos(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_historialmedico'
    model = HistorialMedico
    template_name = 'HistorialMedico/Lista.html'


class CrearHistorialMedico(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_historialmedico'
    form_class = fo.FormularioHistorialMedico
    model = HistorialMedico
    success_url = reverse_lazy('listado_historiales_medicos')
    template_name = 'HistorialMedico/Crear.html'


class ActualizarHistorialMedico(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_historialmedico'
    form_class = fo.FormularioHistorialMedico
    model = HistorialMedico
    success_url = reverse_lazy('listado_historiales_medicos')
    template_name = 'HistorialMedico/Editar.html'


class DetalleHistorialMedico(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_historialmedico'
    model = HistorialMedico
    template_name = 'HistorialMedico/Detalle.html'


class CambiarEstadoHistorialMedico(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_historialmedico'
    form_class = fo.FormularioCambiarEstadoHistorialMedico
    model = HistorialMedico


# ==========================================
# 8. USUARIOS
# ==========================================
class ListadoUsuarios(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_usuario'
    model = Usuario
    template_name = 'Usuario/Lista.html'


class CrearUsuario(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_usuario'
    form_class = fo.FormularioUsuario
    model = Usuario
    success_url = reverse_lazy('listado_usuarios')
    template_name = 'Usuario/Crear.html'


class ActualizarUsuario(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_usuario'
    form_class = fo.FormularioUsuario
    model = Usuario
    success_url = reverse_lazy('listado_usuarios')
    template_name = 'Usuario/Editar.html'


class DetalleUsuario(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_usuario'
    model = Usuario
    template_name = 'Usuario/Detalle.html'


class CambiarEstadoUsuario(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_usuario'
    form_class = fo.FormularioCambiarEstadoUsuario
    model = Usuario


# ==========================================
# 9. ROLES
# ==========================================
class ListadoRoles(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_rol'
    model = Rol
    template_name = 'Rol/Lista.html'


class CrearRol(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_rol'
    form_class = fo.FormularioRol
    model = Rol
    success_url = reverse_lazy('listado_roles')
    template_name = 'Rol/Crear.html'


class ActualizarRol(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_rol'
    form_class = fo.FormularioRol
    model = Rol
    success_url = reverse_lazy('listado_roles')
    template_name = 'Rol/Editar.html'


class DetalleRol(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_rol'
    model = Rol
    template_name = 'Rol/Detalle.html'


class CambiarEstadoRol(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_rol'
    form_class = fo.FormularioCambiarEstadoRol
    model = Rol


# ==========================================
# 10. ESPECIALIDADES
# ==========================================
class ListadoEspecialidades(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_especialidad'
    model = Especialidad
    template_name = 'Especialidad/Lista.html'


class CrearEspecialidad(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_especialidad'
    form_class = fo.FormularioEspecialidad
    model = Especialidad
    success_url = reverse_lazy('listado_especialidades')
    template_name = 'Especialidad/Crear.html'


class ActualizarEspecialidad(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_especialidad'
    form_class = fo.FormularioEspecialidad
    model = Especialidad
    success_url = reverse_lazy('listado_especialidades')
    template_name = 'Especialidad/Editar.html'


class DetalleEspecialidad(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_especialidad'
    model = Especialidad
    template_name = 'Especialidad/Detalle.html'


class CambiarEstadoEspecialidad(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_especialidad'
    form_class = fo.FormularioCambiarEstadoEspecialidad
    model = Especialidad


# ==========================================
# 11. ESTADOS DE TURNO
# ==========================================
class ListadoEstadosTurno(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_estadoturno'
    model = EstadoTurno
    template_name = 'EstadoTurno/Lista.html'


class CrearEstadoTurno(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_estadoturno'
    form_class = fo.FormularioEstadoTurno
    model = EstadoTurno
    success_url = reverse_lazy('listado_estados_turno')
    template_name = 'EstadoTurno/Crear.html'


class ActualizarEstadoTurno(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_estadoturno'
    form_class = fo.FormularioEstadoTurno
    model = EstadoTurno
    success_url = reverse_lazy('listado_estados_turno')
    template_name = 'EstadoTurno/Editar.html'


class DetalleEstadoTurno(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_estadoturno'
    model = EstadoTurno
    template_name = 'EstadoTurno/Detalle.html'


class CambiarEstadoEstadoTurno(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_estadoturno'
    form_class = fo.FormularioCambiarEstadoEstadoTurno
    model = EstadoTurno


# ==========================================
# 12. DISPONIBILIDADES DE AGENDA
# ==========================================
class ListadoDisponibilidadesAgenda(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'app_turnos.view_agendadisponibilidad'
    model = AgendaDisponibilidad
    template_name = 'Disponibilidad/Lista.html'


class CrearDisponibilidadAgenda(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'app_turnos.add_agendadisponibilidad'
    form_class = fo.FormularioAgendaDisponibilidad
    model = AgendaDisponibilidad
    success_url = reverse_lazy('listado_disponibilidades_agenda')
    template_name = 'Disponibilidad/Crear.html'


class ActualizarDisponibilidadAgenda(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_agendadisponibilidad'
    form_class = fo.FormularioAgendaDisponibilidad
    model = AgendaDisponibilidad
    success_url = reverse_lazy('listado_disponibilidades_agenda')
    template_name = 'Disponibilidad/Editar.html'


class DetalleDisponibilidadAgenda(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'app_turnos.view_agendadisponibilidad'
    model = AgendaDisponibilidad
    template_name = 'Disponibilidad/Detalle.html'


class CambiarEstadoDisponibilidadAgenda(CambiarEstadoAjaxMixin, LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'app_turnos.change_agendadisponibilidad'
    form_class = fo.FormularioCambiarEstadoAgendaDisponibilidad
    model = AgendaDisponibilidad