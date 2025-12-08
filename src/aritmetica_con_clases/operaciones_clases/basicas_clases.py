"""
Operaciones Aritmeticas Basicas de la aritemtica matemática como funciones de una clase llamada Calculadora:
- Suma
- Resta
- Multiplicacion
- Division

Todos de dos números únicamente
"""

class Calculadora:

    def __init__(self):
        self.resultado = 0
        
    # Suma de dos numeros
    def sumar(self, numero1: float, numero2: float):
        try:
            numero1 = float(numero1)
            numero2 = float(numero2)
        except e:
            raise TypeError("Parametros Ivalidos, deben de ser números")
        self.resultado = numero1 + numero2
        return self.resultado
    
    # Resta de dos numeros
    def restar(self, numero1: float, numero2: float):
        try:
            numero1 = float(numero1)
            numero2 = float(numero2)
        except e:
            raise TypeError("Parametros Ivalidos, deben de ser números")
        self.resultado = numero1 - numero2
        return self.resultado

    # Multiplicacion de dos numeros
    def multiplicar(self, numero1: float, numero2: float):
        try:
            numero1 = float(numero1)
            numero2 = float(numero2)
        except e:
            raise TypeError("Parametros Ivalidos, deben de ser números")
        self.resultado = numero1 * numero2
        return self.resultado

    # Division de dos numeros
    def dividir(self, numero1: float, numero2: float):
        try:
            numero1 = float(numero1)
            numero2 = float(numero2)
        except e:
            raise TypeError("Parametros Ivalidos, deben de ser números")
        self.resultado = numero1 / numero2
        return self.resultado