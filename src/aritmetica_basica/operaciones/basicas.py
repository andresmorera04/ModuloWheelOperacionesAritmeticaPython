"""
Operaciones Aritmeticas Basicas de la aritemtica matemática:
- Suma
- Resta
- Multiplicacion
- Division

Todos de dos números únicamente
"""

# Suma de dos numeros
def sumarDosNumeros(numero1: float, numero2: float):
    try:
        numero1 = float(numero1)
        numero2 = float(numero2)
    except e:
        raise TypeError("Parametros Ivalidos, deben de ser números")
    return numero1 + numero2

# Resta de dos numeros
def restarDosNumeros(numero1: float, numero2: float):
    try:
        numero1 = float(numero1)
        numero2 = float(numero2)
    except e:
        raise TypeError("Parametros Ivalidos, deben de ser números")
    return numero1 - numero2

# Multiplicacion de dos numeros
def multiplicarDosNumeros(numero1: float, numero2: float):
    try:
        numero1 = float(numero1)
        numero2 = float(numero2)
    except e:
        raise TypeError("Parametros Ivalidos, deben de ser números")
    return numero1 * numero2

# Division de dos numeros
def dividirDosNumeros(numero1: float, numero2: float):
    try:
        numero1 = float(numero1)
        numero2 = float(numero2)
    except e:
        raise TypeError("Parametros Ivalidos, deben de ser números")
    return numero1 / numero2