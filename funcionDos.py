def crear_paciente(id, nombre, raza, edad, diagnostico, costo_servicio):
    paciente = {
        "id": id,
        "nombre": nombre,
        "raza": raza,
        "edad": edad,
        "diagnostico": diagnostico,
        "costo_servicio": costo_servicio
    }
    return paciente