import utilidades


while True:
    print("\n--- MÓDULO DE UTILIDADES ---")
    fecha = input("Ingresa una fecha (YYYY-MM-DD) o salir: ")

    if fecha.strip().lower() == "salir":
        print("Programa finalizado.")
        break

    try:
        semana = utilidades.fecha_semana_despues(fecha)
        mes = utilidades.fecha_mes_antes(fecha)
    except (ValueError, OverflowError):
        print("Fecha inválida. Intenta nuevamente.")
        continue

    print("Una semana después:", semana)
    print("Un mes antes:", mes)

    cad1 = input("Ingresa la primera cadena: ")
    cad2 = input("Ingresa la segunda cadena: ")
    longitud, iguales, sin_mayusculas = utilidades.comparar_cadenas(
        cad1, cad2
    )
    print("Misma longitud:", longitud)
    print("Cadenas iguales:", iguales)
    print("Iguales sin distinguir mayúsculas:", sin_mayusculas)

    texto = input("Ingresa un texto: ")
    palabra = input("Ingresa la palabra que deseas contar: ")
    print("Número de apariciones:", utilidades.contar_palabra(texto, palabra))

    nombre = input("Ingresa tu nombre completo: ")
    print("Nombre en mayúsculas:", utilidades.nombre_mayusculas(nombre)
