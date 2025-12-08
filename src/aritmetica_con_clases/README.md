# Mi Paquete de Operaciones Aritméticas

Biblioteca Python para realizar operaciones aritméticas básicas usando clases y enfocada para Databricks.

## Instalación

### En Databricks Cluster
1. Construye el wheel: `python setup.py bdist_wheel`
2. Sube el archivo `.whl` a un Volumne del Databricks
3. Agrega el Modulo / Biblioteca en las políticas de los cluster

### Instalación local
```bash
pip install mi_paquete_operaciones-1.0.0-py3-none-any.whl
```

## Uso

### Con Clases
```python
from mi_paquete import Calculadora

calc = Calculadora()
resultado = calc.sumar(10, 5)  # 15

```
## Características

- ✅ Operaciones aritméticas básicas por medio de Clases
- ✅ Validación de tipos
- ✅ Manejo de errores
- ✅ Type hints completos
- ✅ Documentación detallada

## Licencia

MIT License