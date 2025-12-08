"""
Mi Paquete de Operaciones Aritméticas
======================================

Biblioteca para realizar operaciones aritméticas básicas
con enfoque funcional.

Módulos:
    - basicas: Funciones para operaciones básicas


Autor: Andrés
Versión: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Andrés"

# Importar funciones del módulo funcional
from operaciones.basicas import (
    sumarDosNumeros,
    restarDosNumeros,
    multiplicarDosNumeros,
    dividirDosNumeros
)

# Definir qué se exporta con "from mi_paquete import *"
__all__ = [
    # Funciones
    'sumarDosNumeros',
    'restarDosNumeros',
    'multiplicarDosNumeros',
    'dividirDosNumeros'
]