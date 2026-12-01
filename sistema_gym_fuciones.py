def crear_socio(numero, nombre, plan):
    socio = {
        "numero": numero,
        "nombre": nombre,
        "plan": plan,
        "pagos": [],
        "actividades": []
    }

    print("Socio creado correctamente.")
    mostrar_diccionario(socio)

    return socio

def listar_socios(lista):
    if len(lista) == 0:
        print("No hay socios registrados.")
    else:
        for socio in lista:
            mostrar_diccionario(socio)

def listar_nombres(lista):
    if len(lista) == 0:
        print("No hay socios registrados.")
    else:
        for i, socio in enumerate(lista):
            print(i, "-", socio["nombre"])

def mostrar_diccionario(dic):
    print("\n datos del socio")
    print("Numero:", dic["numero"])
    print("Nombre:", dic["nombre"])
    print("Plan:", dic["plan"])

    if len(dic["pagos"]) == 0:
        print("Pagos: No tiene pagos registrados.")
    else:
        print("Pagos:", dic["pagos"])

    if len(dic["actividades"]) == 0:
        print("Actividades: No tiene actividades registradas.")
    else:
        print("Actividades:", dic["actividades"])

def calcularTotalPagosLista(lista):
    if len(lista) == 0:
        print("El socio no tiene pagos registrados.")
        return 0

    total = 0

    for pago in lista:
        total += pago

    return total