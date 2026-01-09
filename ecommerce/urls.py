"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.contrib import admin #Importa el panel admin de Django
from django.urls import path, include #path = rutas | include = incluir rutas de apps
from django.conf import settings #Para leer configuraciones (MEDIA)
from django.conf.urls.static import static #Sirve archivos estáticos y media en desarrollo


urlpatterns = [
    path('admin/', admin.site.urls), # Ruta del panel admin original de Django
    path('',include('tienda.urls')), # Rutas de la tienda (página principal)
    path('cuentas/', include('cuentas.urls')), # Rutas de login/registro
    path('panel/', include('adminpanel.urls')), # Rutas del panel admin personalizado
]

# Sirve imágenes subidas (solo en modo DEBUG)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
