def validar_credenciales(numero_intentos, nombre_usuario, contrasena_usuario):
    contador=0
    usuario_bd = "elbicho"
    contrasena_bd = "12345"
    while(contador < numero_intentos):
        if(nombre_usuario == usuario_bd and contrasena_usuario == contrasena_bd):
            print("Excelente papi")
            return True
        else:
            print("Te equivocaste")
            contador += 1
            return False