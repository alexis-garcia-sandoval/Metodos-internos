# principal.py
from operacionordenacion import MetodosOrdenamiento

tamaño = int(input("Dame el tamaño de la lista: "))
objOrd = MetodosOrdenamiento(tamaño)
v = objOrd.insertar()

while True:
    print("\n***** Menú Principal *****")
    print("1. Burbuja")
    print("2. ShellSort")
    print("3. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        while True:
            print("\n***** Menú Burbuja *****")
            print("1. Ingresar Datos")
            print("2. Imprimir Datos")
            print("3. Regresar al Menú Principal")

            subopcion = int(input("Elige una opción: "))

            if subopcion == 1:
                v = objOrd.insertar()
            elif subopcion == 2:
                objOrd.imprimir(v)
            elif subopcion == 3:
                break
            else:
                print("Opción no válida. Inténtalo de nuevo.")

        objOrd.burbuja(v)
        print("\nDatos en ordenados****")
        objOrd.imprimir(v)

    elif opcion == 2:
        tamaño_shell = int(input("Dame el tamaño de lista para ShellSort: "))
        objOrd = MetodosOrdenamiento(tamaño_shell)
        v_shell = objOrd.insertar()

        while True:
            print("\n***** Menú ShellSort *****")
            print("1. Ingresar Datos")
            print("2. Imprimir Datos")
            print("3. Regresar al Menú Principal")

            subopcion = int(input("Elige una opción: "))

            if subopcion == 1:
                v_shell = objOrd.insertar()
            elif subopcion == 2:
                objOrd.imprimir(v_shell)
            elif subopcion == 3:
                break
            else:
                print("Opción no válida. Inténtalo de nuevo.")

    elif opcion == 3:
        # Aquí se agrega un break para salir del bucle principal
        break

    else:
        print("Opción no válida. Inténtalo de nuevo.")
