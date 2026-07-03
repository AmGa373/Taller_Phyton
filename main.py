from funcionUno import validar_credenciales
from funcionDos import crear_paciente
from funcionTres import clasificar_costo

print("Bienvenido a Michin Sanito")
print("***********************************")

nombre=input("Ingrese su nombre de usuario: ")
contrasena=input("Ingrese su contraseña: ")
resultado = validar_credenciales(3, nombre, contrasena)

if(resultado==True):
    id = int(input("Ingrese el ID: "))
    nombre = input("Ingrese el nombre dela mascota: ")
    raza = input("Ingrese la raza de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    diagnostico = input("Ingrese el diagnóstico de la mascota: ")
    costo_servicio = float(input("Ingrese el costo del servicio: "))

    paciente=crear_paciente(id, nombre, raza, edad, diagnostico, costo_servicio)

    clasificacion=clasificar_costo(costo_servicio)
    print(f"Tu costo fue de {costo_servicio} y se considera como {clasificacion}")