def clasificar_costo(costo_servicio):
    if costo_servicio < 100.000:
        return("Servicio de bajo costo")
    elif costo_servicio >= 100.000 and costo_servicio < 350.000:
        return("Servicio de costo medio")
    elif costo_servicio >= 350.000:
        return("Servicio de alto costo")
    else:
        return("costo invalido")