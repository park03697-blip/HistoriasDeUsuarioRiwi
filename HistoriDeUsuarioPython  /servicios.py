from colorama import Fore, Style

def agregar_producto(inventario, nombre, precio, cantidad):
#agrega un producto a la lista del inventario
   
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    print(Fore.LIGHTGREEN_EX + "producto agregado correctamente.")


def mostrar_inventario(inventario):
#Muestra todos los productos del inventario.
    if not inventario:
        print("Inventario vacio.")
        return

    print(Fore.LIGHTBLUE_EX + "INVENTARIO")
    for p in inventario:
        print(f"{p['nombre']} | Precio: {p['precio']} | Cantidad: {p['cantidad']}")


def buscar_producto(inventario, nombre):
#busca un producto por nombre y retorna el dict o None.
    nombre = nombre.lower()
    for p in inventario:
        if p["nombre"].lower() == nombre:
            return p
    return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
#actualiza precio o cantidad de un producto existente
    producto = buscar_producto(inventario, nombre)

    if not producto:
        print("producto no encontrado.")
        return

    if nuevo_precio is not None:
        producto["precio"] = nuevo_precio

    if nueva_cantidad is not None:
        producto["cantidad"] = nueva_cantidad

    print(Fore.GREEN + "producto actualizado.")


def eliminar_producto(inventario, nombre):
#elimina un producto del inventario.
    producto = buscar_producto(inventario, nombre)

    if not producto:
        print(Fore.RED + "producto no encontrado.")
        return

    inventario.remove(producto)
    print("producto eliminado.")


def calcular_estadisticas(inventario):
#Retorna un diccionario con toda la informacion previa
    if not inventario:
        print("no hay productos para calcular estadisticas.")
        return {}

    unidades_totales = sum(p["cantidad"] for p in inventario)
    valor_total = sum(p["precio"] * p["cantidad"] for p in inventario)

    producto_mas_caro = max(inventario, key=lambda p: p["precio"])
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])

    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": producto_mas_caro,
        "producto_mayor_stock": producto_mayor_stock
    }
