from sistema_gym_fuciones import *

lista_bd = []

while True:

    print("\n sistema: ")
    print("1. Crear socio")
    print("2. Listar socios")
    print("3. Registrar pago")
    print("4. Calcular total de pagos")
    print("5. Agregar actividad a un socio")
    print("6. Mostrar actividades de un socio")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":

        numero = len(lista_bd) + 10000
        nombre = input("Ingrese el nombre del socio: ")
        plan = input("Ingrese el plan del socio: ")

        nuevo = crear_socio(numero, nombre, plan)
        lista_bd.append(nuevo)

    elif opcion == "2":

        listar_socios(lista_bd)

    elif opcion == "3":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:

            id = int(input("Ingrese el ID del socio: "))

            if id >= 0 and id < len(lista_bd):

                pago = float(input("Ingrese el monto del pago: "))
                lista_bd[id]["pagos"].append(pago)

                print("Pago registrado correctamente.")

            else:
                print("ID de socio incorrecto.")

    elif opcion == "4":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:

            id = int(input("Ingrese el ID del socio: "))

            if id >= 0 and id < len(lista_bd):

                total = calcularTotalPagosLista(
                    lista_bd[id]["pagos"]
                )

                print("El total de pagos es:", total)

            else:
                print("ID de socio incorrecto.")

    elif opcion == "5":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:

            id = int(input("Ingrese el ID del socio: "))

            if id >= 0 and id < len(lista_bd):

                actividad = input("Ingrese la actividad: ")
                lista_bd[id]["actividades"].append(actividad)

                print("Actividad agregada correctamente.")

            else:
                print("ID de socio incorrecto.")

    elif opcion == "6":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:

            id = int(input("Ingrese el ID del socio: "))

            if id >= 0 and id < len(lista_bd):

                actividades = lista_bd[id]["actividades"]

                if len(actividades) == 0:
                    print("El socio no tiene actividades registradas.")
                else:
                    print("Actividades del socio:")
                    for actividad in actividades:
                        print("-", actividad)

            else:
                print("ID de socio incorrecto.")

    elif opcion == "7":

        print("Chau!")
        break

    else:
        print("Opcion incorrecta. Intente nuevamente.")