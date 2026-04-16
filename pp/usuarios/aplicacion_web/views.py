from django.shortcuts import render,redirect
from aplicacion_web.models import Usuario,Rol,TipoDocumento
from django.contrib import messages
import hashlib


# Create your views here.
def inicio(request):
    return render(request, 'index.html')


def usuarios_inicio(request):
    user=Usuario.objects.all()
    rol=Rol.objects.all()
    Doc=TipoDocumento.objects.all()
    
    context={

        'user':user,
        'rol':rol,
        'Doc':Doc,

    }
    return render(request, 'tabla_usuarios.html' , context)

def encriptar_md5(contrasena):
    return hashlib.md5(contrasena.encode()).hexdigest()

def agregarUsuario(request):
        if request.method=='POST':
            usuario_Id=request.POST.get("usuario_Id")
            Primer_Nombre=request.POST.get("Primer_Nombre")
            Segundo_Nombre=request.POST.get("Segundo_Nombre")
            Primer_Apellido=request.POST.get("Primer_Apellido")
            Segundo_Apellido=request.POST.get("Segundo_Apellido")
            email=request.POST.get("email")
            contrasena=request.POST.get("contrasena")
            telefono=request.POST.get("telefono")
#            bloqueado=request.POST.get("bloqueado")
#            fecha_creacion=request.POST.get("fecha_creacion")
            numero_documento=request.POST.get("numero_documento")
            id_rol=request.POST.get("id_rol")
            id_TipoDocumento=request.POST.get("id_TipoDocumento")

            rol = Rol.objects.get(pk=id_rol)
            tipo_doc = TipoDocumento.objects.get(pk=id_TipoDocumento)

            Usuario.objects.create(
            #    id_rol=id_rol,
                Primer_Nombre=Primer_Nombre,
                Segundo_Nombre=Segundo_Nombre,
                Primer_Apellido=Primer_Apellido,
                Segundo_Apellido=Segundo_Apellido,                
                email=email,
                contrasena = encriptar_md5(contrasena),
                telefono=telefono,
                numero_documento=numero_documento,
                          
                id_rol=rol,
                id_TipoDocumento=tipo_doc,                
            )
            messages.success(request, 'Registro Agregado con Exito')
            print(Usuario)
        
            print("usuario AGREGADO CON EXITO")

            return redirect('usuarios_inicio')
        else:
            print("usuario SUCEDIDO UN ERROR")
            return redirect('usuarios_inicio')
        return redirect('usuarios_inicio')



def editarUsuario(request, id):

    usuario_Obtener_Id = Usuario.objects.get(usuario_Id=id)

    if request.method == 'POST':

        usuario_Obtener_Id.Primer_Nombre = request.POST.get("Primer_Nombre")
        usuario_Obtener_Id.Segundo_Nombre = request.POST.get("Segundo_Nombre")
        usuario_Obtener_Id.Primer_Apellido = request.POST.get("Primer_Apellido")
        usuario_Obtener_Id.Segundo_Apellido = request.POST.get("Segundo_Apellido")
        usuario_Obtener_Id.email = request.POST.get("email")
        usuario_Obtener_Id.contrasena = request.POST.get("contrasena")
        usuario_Obtener_Id.telefono = request.POST.get("telefono")
        usuario_Obtener_Id.numero_documento = request.POST.get("numero_documento")

        id_rol = request.POST.get("id_rol")
        id_TipoDocumento = request.POST.get("id_TipoDocumento")

        usuario_Obtener_Id.id_rol = Rol.objects.get(pk=id_rol)
        usuario_Obtener_Id.id_TipoDocumento = TipoDocumento.objects.get(pk=id_TipoDocumento)

        usuario_Obtener_Id.save()
        messages.success(request, 'Registro Agregado con Exito')

        return redirect('usuarios_inicio')
        
    else:
        print("usuario SUCEDIDO UN ERROR")
        return redirect('usuarios_inicio')

        


##############################################################################
def ROL_inicio(request):
    rol=Rol.objects.all()
    
    context={

        'rol':rol,

    }
    return render(request, 'tabla_rol.html' , context)

def agregarROL(request):
        if request.method=='POST':

            id_rol=request.POST.get("id_rol")
            tipo_rol=request.POST.get("tipo_rol")

            Rol.objects.create(
            #    id_rol=id_rol,
                tipo_rol=tipo_rol,
            )
            messages.success(request, 'Registro Agregado con Exito')
        
            print("ROL AGREGADO CON EXITO")

            return redirect('ROL_inicio')
        else:
            print("HA SUCEDIDO UN ERROR")
            return redirect('ROL_inicio')
        return redirect('ROL_inicio')
        

def tipodedocumentacion_inicio(request):
    Doc=TipoDocumento.objects.all()
    
    context={

        'Doc':Doc,

    }
    return render(request, 'tabla_tipodocumetosusuarios.html' , context)

def agregarTipodocumento(request):
        if request.method=='POST':

            id_TipoDocumento=request.POST.get("id_TipoDocumento")
            nombre=request.POST.get("nombre")

            TipoDocumento.objects.create(
            #    id_rol=id_rol,
                nombre=nombre,
            )
            messages.success(request, 'Registro Agregado con Exito')
        
            print("documento AGREGADO CON EXITO")

            return redirect('tipodedocumentacion_inicio')
        else:
            print("HA SUCEDIDO UN ERROR")
            return redirect('tipodedocumentacion_inicio')
        return redirect('tipodedocumentacion_inicio')