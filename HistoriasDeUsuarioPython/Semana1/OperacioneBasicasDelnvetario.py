
# El programa debe solicitar tres datos obligatorios: nombre, precio y cantidad.
# Si el usuario ingresa un valor inválido en precio o cantidad, el sistema debe mostrar un mensaje de error y pedir nuevamente el dato.
# El cálculo del costo total debe realizarse correctamente y mostrarse de forma clara.
# El código debe estar estructurado, comentado y sin errores de sintaxis.
# El diagrama de flujo debe reflejar las tres fases: entrada, procesamiento y salida.

# inventario ((moodle riwi)

#mensaje y variable que pide al usuario el producto que desea llevar
print("Bienvenido/a, ingresa los productos que deseas llevar en tu compra.")
usser = input("Ingresa tu nombre: ")
while True:
    product = input("ingrese el nombre del producto: ") 
    if product.isdigit():
            print("ERROR, el nombre no puede ser solo números.")
            continue
    break

while True: #primer bucle del codigo
    try: #maneja un error sin detener el bucle
        
        #variable que solicita al usuario el costo del producto
        cost = float(input("Ingrese el precio del producto: "))
        #condicional para verificar que solo se ingresen valores numericos
        if cost <=0:
            print("Error, debes ingresar un valor valido")
            continue
        break # si los datos son validos salimos del bucle
    #excepcion que se muestra cuando el try falla
    except ValueError:
        #mensaje que se imprime en caso de que usuario ingrese un dato erroneo
        print("ERROR, debes de ingresar un valor numerico.")
    
  

#segundo bucle del codigo
while True:
    try: #maneja un error sin detener el bucle 
        
        #variable que solicita la cantidad de productos 
        quan = int(input("Ingrese la cantidad de producto que desea comprar: "))
        #condicional para verificar que solo se ingresen valores numericos
        if quan <=0:
            print("Error, debes ingresar un valor valido")
            continue
        break # si los datos son validos salimos del bucle
    
    #excepcion que se muestra cuando el try falla
    except ValueError:  
        #mensaje que se imprime en caso de que usuario ingrese un dato erroneo
        print("ERROR, debes de ingresar un valor numerico.") 

#variable en la cual almacenamos el proceso de multiplicacion de costo x cantidad.
value = cost * quan 

#imprime los datos del proceso
print(f"{usser}, Los datos de su compra son los sigientes:")
print(f"datos del producto | product: {product} | cost: {cost} | quan: {quan} value: {value}") 

#este programa nos ayuda a organizar los productos
#el valor unitario y el valor total de toda una compra como un recibo 
#de compra mediante los datos proporcionados por el usuario.
