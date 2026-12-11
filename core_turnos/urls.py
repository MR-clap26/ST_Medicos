"""
URL configuration for core_turnos project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
1. Add an import:  from my_app import views
2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
1. Add an import:  from other_app.views import Home
2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
1. Import the include() function: from django.urls import include, path
2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from app_turnos import views

schema_view = get_schema_view(
    openapi.Info(
        title="ST Médicos API",
        default_version="v1",
        description="Documentación de endpoints del Sistema de Turnos Médicos ST Médicos.",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
    path('', views.Bienvenida, name='bienvenida'),
    path('Home', views.Home, name='home'),
    path('app_turnos/', include('app_turnos.urls')),  # Incluye las URLs de la app_turnos
]

handler404 = 'app_turnos.views.Error_404'

handler403 = 'app_turnos.views.Error_403'