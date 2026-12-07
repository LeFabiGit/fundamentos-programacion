from datetime import datetime, timedelta
from calendar import monthrange
import re

def fecha_semana_despues(fecha_str):
    """Devuelve la fecha correspondiente a siete días después."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    return(fecha + timedelta(days=7)).isoformat()

def fecha_mes_antes(fecha_str):
    """Devuelve la fecha de un mes antes, ajustando el día si es necesario."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    anio = fecha.year
    mes = fecha.month - 1

    if mes == 0:
        mes = 12
        anio -= 1

    ultimo_dia = monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia)
    return fecha.replace(year=anio, month=mes, day=dia).isoformat()


def comparar_cadenas(cad1, cad2):
    """Compara la longitud, igualdad exacta e igualdad sin mayúsculas."""
    return (len(cad1) == len(cad2), cad1 == cad2,
            cad1.casefold() == cad2.casefold())


def contar_palabra(texto, palabra):
    """Cuenta las apariciones de una palabra completa sin distinguir mayúsculas."""
    if not palabra.strip():
        return 0
    patron = r"\b" + re.escape(palabra.strip()) + r"\b"
    return len(re.findall(patron, texto, re.IGNORECASE))


def nombre_mayusculas(nombre):
    """Convierte un nombre completo a mayúsculas."""
    return nombre.upper()
