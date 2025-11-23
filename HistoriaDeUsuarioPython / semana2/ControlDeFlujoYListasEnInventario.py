
# El sistema debe mostrar siempre el menú principal hasta que el usuario seleccione salir.
# Los productos deben almacenarse en una lista de diccionarios.
# El menú debe manejar opciones inválidas sin cerrar el programa.
# Se debe calcular y mostrar correctamente el valor total del inventario y el número total de productos.
# El código debe estar modularizado en funciones, comentado y legible.

## Control de flujo y manejo de listas en el inventario

#List
grosery = []

#function to request product data
def add_products():
#request produc
#first loop
    while True:
        try: #keyword that prevents the loop from stopping even if there is an error
            print("Agregar producto.")
            name =input("Ingrese el nombre del producto: ")
            if name.isdigit(): #method that checks if the string contains numbers or not
                print ("ERROR, ingrese un nombre valido.")
                continue
            break
        except TypeError:
            print ("ERROR, el nombre del producto no puede ser un numero.")

#request produc price
#second loop

    while True:
        try: #keyword that prevents the loop from stopping even if there is an error
            price = int(input("Ingrese el precio del producto: "))
            if price < 0:
                print ("ERROR, el valor no puede ser negativo.")
                continue
            break 
        except ValueError:
            print("Error: debe ingresar un número válido.")
    
#request produc amount
#third loop
    while True:
        try: #keyword that prevents the loop from stopping even if there is an error
            quan = int(input("Ingrese la cantidad de productos que sea llevar: "))
            if quan < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Error: debe ingresar un número entero.")

# Dictionary
    producto = {
        "name": name,
        "price": price,
        "quan": quan
    }
    #method for adding products
    grosery.append(producto)
    print(f"Producto {name} agregado con éxito.")

#function to show all products
def show_grosery():
    print("Buscar producto.")
    print("Actualmente tienes en tu inventario los siguientes productos")
    if len(grosery)==0:
        print ("Error, no se han encontrado productos en el invetario.")
        return

    for producto in grosery:
        print(f"producto: {producto["nombre"]} | Precio: {producto["price"]} | Cantidad: {producto["quan"]}")

# function to calculate the total value of the all products
def compile_statistics():
    print("estadistica del inventario")

    if len(grosery) == 0:
        print("No hay productos para calcular estadísticas.")
        return
    total_value = 0
    total_quan = 0

        # explore the inventory
        #prod: variable that stores information
    for prod in grosery:
        total_value += prod["price"] * prod["quan"]
        total_quan += prod["quan"]

    print(f"Valor total del inventario: {total_value}")
    print(f"Cantidad total de productos registrados: {total_quan}")

# menu function
def menu():
    #fourth loop
    while True:
        print("Bienvenido/a al menu principal")
        print ("1) Agregar producto.")
        print ("2) Mostrar todo en el inventario.")
        print ("3) Ver el valor total de la compra.")
        print ("4) Salir") 

        option = input("Ingresa una opcion: ")
        if option == "1":
            add_products()
        elif option == "2":
            show_grosery()
        elif option=="3":
            compile_statistics()
        elif option== "4":
            print("Saliendo del programa... ¡Hasta luego!")
            break
        else:
            print("Opcion invalida, porfavor intenta de nuevo")

# Star
menu()