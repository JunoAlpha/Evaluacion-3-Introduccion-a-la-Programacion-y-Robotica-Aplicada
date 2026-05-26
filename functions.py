from rutificador import Rut
from rutificador.exceptions import ErrorValidacionRut
import re
import bcrypt

class Usuario:
    def __init__(self, nombre, apellido_paterno, apellido_materno, rut, contraseña_final):
        self.rut = rut
        self.nombre = nombre
        self.apellido_paterno = apellido_paterno
        self.apellido_materno = apellido_materno
        self.contraseña_final = contraseña_final

usuarios = []

def menuPrincipal():
    print("==========================================")
    print("============  MENÚ PRINCIPAL  ============")
    print("             1. Ingreso de usuarios")
    print("             2. Revision de usuarios")
    print("             3. Salir")
    print("==========================================")
    try:
        opcion = int(input("Ingrese una opcion: "))
    except ValueError:
        print("Opcion no valida, debe ingresar un numero entre 1 y 3")
        return
    match opcion:
        case 1:
            ingresoUsuarios()
        case 2:
            revisionUsuarios()
        case 3:
            print("Hasta luego")
            return
        case _:
            print("Opcion no valida, debe ingresar un numero entre 1 y 3")
            return menuPrincipal()
    

def ingresoUsuarios():
    while True:
        try: 
            nombre = input("Ingrese el primer nombre del empleado: ")
            if not nombre or not all(c.isalpha() or c.isspace() for c in nombre):
                raise ValueError("Ingrese un nombre válido (solo letras y espacios).")
            break
        except ValueError as Error:
            print(Error)   
    while True:
        try: 
            apellido_paterno = input("Ingrese el apellido paterno del empleado: ")
            if not apellido_paterno or not all(c.isalpha() or c.isspace() for c in apellido_paterno):
                raise ValueError("Ingrese un apellido paterno válido (solo letras y espacios).")
            break
        except ValueError as Error:
                print(Error)
    while True:
        try: 
            apellido_materno = input("Ingrese el apellido materno del empleado: ")
            if not apellido_materno or not all(c.isalpha() or c.isspace() for c in apellido_materno):
                raise ValueError("Ingrese un apellido materno válido (solo letras y espacios).")
            break
        except ValueError as Error:
            print(Error)
    while True:
        try:
            rut = Rut(input("Ingrese el rut del empleado: "))
            break
        except ErrorValidacionRut as e:
            print(f"Error:{e.codigo_error}")
    while True:
        try:
            contraseña_string = input("Ingrese la contraseña del empleado: ")
            if validarContraseñaSegura(contraseña_string):
                contraseña_final = bcrypt.hashpw(contraseña_string.encode("utf-8"), bcrypt.gensalt())
                break
        except ValueError as Error:
            print(Error)

    usuario_final = Usuario(nombre, apellido_paterno, apellido_materno, rut, contraseña_final)
    usuarios.append(usuario_final)
    print("Usuario agregado exitosamente")
    
    opcion = input("\n¿Desea ingresar otro empleado? (s/n): ").strip().lower()
    if opcion in ["s", "si", "sí"]:
        print("==========================================")
        ingresoUsuarios()
    else:
        print("Volviendo al menú principal...")
        menuPrincipal()



def validarContraseñaSegura(contraseña):
    if len(contraseña) < 8:
        raise ValueError("La contraseña debe tener al menos 8 caracteres.")
    
    if not re.search(r"[A-Z]", contraseña):
        raise ValueError("La contraseña debe contener al menos una letra mayúscula.")
    
    if not re.search(r"[a-z]", contraseña):
        raise ValueError("La contraseña debe contener al menos una letra minúscula.")
    
    if not re.search(r"\d", contraseña):
        raise ValueError("La contraseña debe contener al menos un número.")
    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>\-]", contraseña):
        raise ValueError("La contraseña debe contener al menos un carácter especial.")
    
    return True


def revisionUsuarios():
    for usuario in usuarios:
        print("RUT: ", usuario.rut)
        print("Nombre: ", usuario.nombre)
        print("Apellido Paterno: ", usuario.apellido_paterno)
        print("Apellido Materno: ", usuario.apellido_materno)
    return



