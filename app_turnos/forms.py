from django import forms
from django.contrib.auth.models import Group, Permission
from . import models as mo

str_opcion = '-- Selecciona una opción --'


class FormularioRol(forms.ModelForm):
    class Meta:
        model = mo.Rol
        fields = [
            'nombre',
            'descripcion',
        ]
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Nombre del rol...',
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Descripción del rol...',
                }
            ),
        }


class FormularioCambiarEstadoRol(forms.ModelForm):
    class Meta:
        model = mo.Rol
        fields = ['habilitado']


class FormularioUsuario(forms.ModelForm):
    class Meta:
        model = mo.Usuario
        fields = [
            'username',
            'email',
            'nombre',
            'rut',
            'telefono',
            'fecha_nacimiento',
            'rol',
        ]
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Nombre de usuario...',
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'type': 'email',
                    'class': 'form-control',
                    'placeholder': 'correo@ejemplo.cl',
                }
            ),
            'nombre': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Nombre completo...',
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': '12345678-9',
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': '+56 9 1234 5678',
                }
            ),
            'fecha_nacimiento': forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                }
            ),
            'rol': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['rol'].empty_label = str_opcion


class FormularioCambiarEstadoUsuario(forms.ModelForm):
    class Meta:
        model = mo.Usuario
        fields = ['habilitado']


class FormularioEspecialidad(forms.ModelForm):
    class Meta:
        model = mo.Especialidad
        fields = [
            'nombre',
            'descripcion',
        ]
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Nombre de especialidad...',
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Descripción de especialidad...',
                }
            ),
        }


class FormularioCambiarEstadoEspecialidad(forms.ModelForm):
    class Meta:
        model = mo.Especialidad
        fields = ['habilitado']


class FormularioEspecialista(forms.ModelForm):
    class Meta:
        model = mo.Especialista
        fields = [
            'usuario',
            'especialidad',
            'registro_medico',
        ]
        widgets = {
            'usuario': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'especialidad': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'registro_medico': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Registro médico...',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['usuario'].empty_label = str_opcion
        self.fields['especialidad'].empty_label = str_opcion


class FormularioCambiarEstadoEspecialista(forms.ModelForm):
    class Meta:
        model = mo.Especialista
        fields = ['habilitado']


class FormularioPaciente(forms.ModelForm):
    class Meta:
        model = mo.Paciente
        fields = [
            'usuario',
            'prevision',
        ]
        widgets = {
            'usuario': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'prevision': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Previsión (FONASA / ISAPRE)...',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['usuario'].empty_label = str_opcion


class FormularioCambiarEstadoPaciente(forms.ModelForm):
    class Meta:
        model = mo.Paciente
        fields = ['habilitado']


class FormularioConfiguracion(forms.ModelForm):
    class Meta:
        model = mo.Configuracion
        fields = [
            'especialista',
            'duracion_consulta',
            'dias_atencion',
        ]
        widgets = {
            'especialista': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'duracion_consulta': forms.NumberInput(
                attrs={
                    'type': 'number',
                    'class': 'form-control',
                    'placeholder': 'Duración en minutos...',
                }
            ),
            'dias_atencion': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Ej: Lunes a Viernes',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['especialista'].empty_label = str_opcion


class FormularioCambiarEstadoConfiguracion(forms.ModelForm):
    class Meta:
        model = mo.Configuracion
        fields = ['habilitado']


class FormularioAgendaDisponibilidad(forms.ModelForm):
    class Meta:
        model = mo.AgendaDisponibilidad
        fields = [
            'estado_disponibilidad',
            'descripcion',
        ]
        widgets = {
            'estado_disponibilidad': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Estado de disponibilidad...',
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                }
            ),
        }


class FormularioCambiarEstadoAgendaDisponibilidad(forms.ModelForm):
    class Meta:
        model = mo.AgendaDisponibilidad
        fields = ['habilitado']


class FormularioAgenda(forms.ModelForm):
    class Meta:
        model = mo.Agenda
        fields = [
            'especialista',
            'configuracion',
            'fecha_hora_inicio',
            'fecha_hora_fin',
            'disponibilidad',
        ]
        widgets = {
            'especialista': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'configuracion': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'fecha_hora_inicio': forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                }
            ),
            'fecha_hora_fin': forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                }
            ),
            'disponibilidad': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['especialista'].empty_label = str_opcion
        self.fields['configuracion'].empty_label = str_opcion
        self.fields['disponibilidad'].empty_label = str_opcion


class FormularioCambiarEstadoAgenda(forms.ModelForm):
    class Meta:
        model = mo.Agenda
        fields = ['habilitado']


class FormularioEstadoTurno(forms.ModelForm):
    class Meta:
        model = mo.EstadoTurno
        fields = [
            'estado',
            'descripcion',
        ]
        widgets = {
            'estado': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Estado del turno...',
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                }
            ),
        }


class FormularioCambiarEstadoEstadoTurno(forms.ModelForm):
    class Meta:
        model = mo.EstadoTurno
        fields = ['habilitado']


class FormularioTurno(forms.ModelForm):
    class Meta:
        model = mo.Turno
        fields = [
            'paciente',
            'especialista',
            'fecha_hora',
            'estado',
            'motivo_consulta',
        ]
        widgets = {
            'paciente': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'especialista': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'fecha_hora': forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                }
            ),
            'estado': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'motivo_consulta': forms.Textarea(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Motivo de consulta...',
                    'rows': 4,
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['paciente'].empty_label = str_opcion
        self.fields['especialista'].empty_label = str_opcion
        self.fields['estado'].empty_label = str_opcion


class FormularioCambiarEstadoTurno(forms.ModelForm):
    class Meta:
        model = mo.Turno
        fields = ['habilitado']


class FormularioHistorialMedico(forms.ModelForm):
    class Meta:
        model = mo.HistorialMedico
        fields = [
            'turno',
            'paciente',
            'especialista',
            'diagnostico',
            'tratamiento',
            'observaciones',
        ]
        widgets = {
            'turno': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'paciente': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'especialista': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'diagnostico': forms.Textarea(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Diagnóstico clínico...',
                    'rows': 4,
                }
            ),
            'tratamiento': forms.Textarea(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Tratamiento indicado...',
                    'rows': 4,
                }
            ),
            'observaciones': forms.Textarea(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Observaciones adicionales...',
                    'rows': 3,
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['turno'].empty_label = str_opcion
        self.fields['paciente'].empty_label = str_opcion
        self.fields['especialista'].empty_label = str_opcion


class FormularioCambiarEstadoHistorialMedico(forms.ModelForm):
    class Meta:
        model = mo.HistorialMedico
        fields = ['habilitado']


class FormularioAuditoriaTurno(forms.ModelForm):
    class Meta:
        model = mo.AuditoriaTurno
        fields = [
            'turno',
            'estado_anterior',
            'estado_nuevo',
            'modificado_por',
            'comentario',
        ]
        widgets = {
            'turno': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'estado_anterior': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Estado anterior...',
                }
            ),
            'estado_nuevo': forms.TextInput(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Estado nuevo...',
                }
            ),
            'modificado_por': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'comentario': forms.Textarea(
                attrs={
                    'type': 'text',
                    'class': 'form-control',
                    'placeholder': 'Comentario de auditoría...',
                    'rows': 3,
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['turno'].empty_label = str_opcion
        self.fields['modificado_por'].empty_label = str_opcion


class FormularioCambiarEstadoAuditoriaTurno(forms.ModelForm):
    class Meta:
        model = mo.AuditoriaTurno
        fields = ['habilitado']



class FormularioGrupo(forms.ModelForm):
    name = forms.CharField(
        label='Nombre del grupo',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del grupo...',
            }
        ),
    )
    permissions = forms.ModelMultipleChoiceField(
        label='Permisos',
        queryset=Permission.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )
    usuarios = forms.ModelMultipleChoiceField(
        label='Usuarios asignados',
        queryset=mo.Usuario.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['usuarios'].initial = self.instance.user_set.all()

    def save(self, commit=True):
        grupo = super().save(commit=commit)
        if commit:
            grupo.user_set.set(self.cleaned_data['usuarios'])
        return grupo