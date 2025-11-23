#bibliotecas importadas

import csv
import json
from colorama import Fore, Style


# guarda CSV

def guardar_csv(inventario, ruta, incluir_header=True):
#def que guarda el inventario en formato CSV
#encoding="utf-8 = permite guardar caracteres como comas, tildes, emojis y de mas
    if not inventario:
        print(Fore.BLUE + "inventario vacío. No se puede guardar.")
        return

    try:
        with open(ruta, "w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)

            if incluir_header:
                writer.writerow(["nombre", "precio", "cantidad"])

            for p in inventario:
                writer.writerow([p["nombre"], p["precio"], p["cantidad"]])

        print(f"CSV guardado en {ruta}")

    except PermissionError:
        print("no tienes permisos para escribir en ese archivo.")
    except Exception as e:
        print(f"Error inesperado: {e}")


# carga CSV
def cargar_csv(ruta):
    #carga productos desde un CSV validado y retorna lista + errores
    #encoding="utf-8 = permite guardar caracteres como comas, tildes, emojis y de mas
    productos = []
    filas_invalidas = 0

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            reader = csv.reader(archivo)
            encabezado = next(reader)

            if encabezado != ["nombre", "precio", "cantidad"]:
                print("Encabezado incorrecto.")
                return [], 0

            for fila in reader:
                if len(fila) != 3:
                    filas_invalidas += 1
                    continue

                nombre, precio, cantidad = fila

                try:
                    precio = float(precio)
                    cantidad = int(cantidad)

                    if precio < 0 or cantidad < 0:
                        raise ValueError

                    productos.append({
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    })

                except ValueError:
                    filas_invalidas += 1

        return productos, filas_invalidas

    except FileNotFoundError:
        print("Archivo no encontrado.")
    except Exception as e:
        print(f"Error leyendo CSV: {e}")

    return [], 0


# guardar json
def guardar_json(inventario, ruta):
#def que Guarda el inventario en JSON
#encoding="utf-8 = permite guardar caracteres como comas, tildes, emojis y de mas
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(inventario, archivo, indent=4)

        print(f"JSON guardado en {ruta}")

    except Exception as e:
        print(f"Error guardando JSON: {e}")


# cargar json
def cargar_json(ruta):
#Carga un JSON valido y retorna inventario
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            inventario = json.load(archivo)

        # Validación mínima
        for p in inventario:
            if not all(k in p for k in ("nombre", "precio", "cantidad")):
                raise ValueError("Estructura invalida en JSON.")

        print(f"JSON cargado correctamente.")
        return inventario

    except FileNotFoundError:
        print("Archivo JSON no encontrado.")
    except Exception as e:
        print(f"error leyendo JSON: {e}")
        return []
