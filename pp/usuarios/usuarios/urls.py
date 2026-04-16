"""
URL configuration for usuarios project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from aplicacion_web import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name="inicio"),
    
    #USUARIO
    path('usuarios/', views.usuarios_inicio, name="usuarios_inicio"),
    path('agregarUsuario/', views.agregarUsuario, name="agregarUsuario"),
    path('editarUsuario/<int:id>', views.editarUsuario, name="editarUsuario"),


    #USUARIO
    # TIPO ROL
    path('rol/', views.ROL_inicio, name="ROL_inicio"),
    path('guardarRol/', views.agregarROL, name="agregarROL"),

    # TIPO ROL

    #tipo DOCUMENTACION
    path('tipoDocumentacion/', views.tipodedocumentacion_inicio , name="tipodedocumentacion_inicio"),
    path('guardarTipoDocumentoUsuario/', views.agregarTipodocumento, name="agregarTipodocumento"),

    #tipo DOCUMENTACION

]
