from django.db import models

# Create your models here.

# Tabla ROL
class Rol(models.Model):
    id_rol = models.AutoField(primary_key=True)
    tipo_rol = models.CharField(max_length=150)

    def __str__(self):
        return

# Tabla Tipo de Documento
class TipoDocumento(models.Model):
    id_TipoDocumento = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return

# Tabla Usuarios
class Usuario(models.Model):
    usuario_Id = models.AutoField(primary_key=True)
    
    Primer_Nombre = models.CharField(max_length=100)
    Segundo_Nombre = models.CharField(max_length=100)
###########################################################################    
    Primer_Apellido = models.CharField(max_length=100)
    Segundo_Apellido = models.CharField(max_length=100)
###########################################################################


    email = models.CharField(max_length=100)
    contrasena = models.CharField(max_length=500)
    telefono = models.IntegerField(default=0)
    bloqueado = models.BooleanField(default=False)


    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
#en relacion con la tabla de TIPO DE DOCUMENTO
    numero_documento = models.CharField(max_length=150)
    

###########################################################################

    # Llaves foráneas
    id_rol = models.ForeignKey(Rol, on_delete=models.CASCADE)
    id_TipoDocumento = models.ForeignKey(TipoDocumento, on_delete=models.CASCADE)


###########################################################################


    def __str__(self):
        return 