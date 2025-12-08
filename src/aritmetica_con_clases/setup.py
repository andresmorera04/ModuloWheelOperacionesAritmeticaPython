"""
Setup configuration for mi_paquete
"""

from setuptools import setup, find_packages
from pathlib import Path

# Leer el README para la descripción larga
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name='operaciones_clases',
    version='1.0.0',
    author='Andrés',
    author_email='andres.morera04@gmail.com',
    description='Biblioteca de operaciones aritméticas básicas para Databricks usando Clases',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/andresmorera04/ModuloWheelOperacionesAritmeticaPython.git',
    
    # Definir paquetes a incluir
    packages=find_packages(),
    
    # Clasificadores PyPI
    classifiers=[
        'Development Status :: Beta',
        'Intended Audience :: Desarrolladores',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    
    # Versión mínima de Python
    python_requires='>=3.8',
    
    # Dependencias del paquete
    install_requires=[
        # Este ejemplo no tiene dependencias externas
        # Ejemplo: 'numpy>=1.20.0',
        # Ejemplo: 'pandas>=1.3.0',
    ],
    
    # Dependencias opcionales
    extras_require={
        #'dev': [
        #    'pytest>=7.0.0',
        #    'pytest-cov>=3.0.0',
        #    'black>=22.0.0',
        #    'flake8>=4.0.0',
        #    'mypy>=0.950',
        #],
        #'test': [
        #    'pytest>=7.0.0',
        #    'pytest-cov>=3.0.0',
        #],
    },
    
    # Incluir archivos adicionales
    include_package_data=True,
    
    # Palabras clave para búsqueda
    keywords='operaciones aritmeticas basicas con Clases modulo databricks',
    
    # Configuración del paquete
    zip_safe=False,
)