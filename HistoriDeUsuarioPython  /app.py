# ---------------------------------------------------------
# app.py
# Menú principal del inventario avanzado
# ---------------------------------------------------------

from servicios import *
from archivos import guardar_csv, cargar_csv, guardar_json, cargar_json
from colorama import Fore, Style

inventario = []


def menu():
    while True:
        print(Fore.GREEN + "MENU PRINCIPAL")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Buscar producto")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Estadísticas")
        print("7. Guardar CSV")
        print("8. Cargar CSV")
        print("9. Guardar JSON")
        print("10. Cargar JSON")
        print("11. Salir")

        opcion = input("Seleccione una opcion: ")

        # agregar productos
        
        if opcion == "1":
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))
            agregar_producto(inventario, nombre, precio, cantidad)

        # mostrar productos
        elif opcion == "2":
            mostrar_inventario(inventario)

      #buscar producto
        elif opcion == "3":
            nombre = input("Nombre a buscar: ")
            prod = buscar_producto(inventario, nombre)
            print(prod if prod else "producto no encontrado")

        #actualizar producto
        elif opcion == "4":
            nombre = input("Producto a actualizar: ")

            nuevo_precio = input("Nuevo precio (ENTER para omitir): ")
            nueva_cantidad = input("Nueva cantidad (ENTER para omitir): ")

            actualizar_producto(
                inventario,
                nombre,
                float(nuevo_precio) if nuevo_precio else None,
                int(nueva_cantidad) if nueva_cantidad else None
            )

        # eliminar
        elif opcion == "5":
            nombre = input("producto a eliminar: ")
            eliminar_producto(inventario, nombre)

        #etadisticas
        elif opcion == "6":
            datos = calcular_estadisticas(inventario)
            print(Fore.YELLOW + "ESTADISTICAS")
            for k, v in datos.items():
                print(k, ":", v)

        #Guardar CSV

        elif opcion == "7":
            ruta = input("Ruta del archivo CSV: ")
            guardar_csv(inventario, ruta)

        #cargar CSV
        elif opcion == "8":
            ruta = input("Ruta del archivo CSV a cargar: ")
            nuevos, errores = cargar_csv(ruta)

            if nuevos:
                print(f"CSV cargado. Filas inválidas: {errores}")
                inventario.clear()
                inventario.extend(nuevos)
            else:
                print("no se cargo informacion.")

        #guardar json
        elif opcion == "9":
            ruta = input("Ruta del archivo JSON: ")
            guardar_json(inventario, ruta)

        #importar json
        elif opcion == "10":
            ruta = input("Ruta del archivo JSON a cargar: ")
            inventario_json = cargar_json(ruta)

            if inventario_json:
                inventario.clear()
                inventario.extend(inventario_json)

        #salir
        elif opcion == "11":
            print(Fore.LIGHTMAGENTA_EX + "cerrando el programa...¡Hasta lueo!")
            break

        else:
            print("opción invalida.")


menu()
