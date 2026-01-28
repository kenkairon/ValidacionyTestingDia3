# 🧪 Suite de Tests para Pipeline de Ventas
| Autor            | Fecha        | Día |
|------------------|--------------|----------|
| **Carlos Vásquez** |28 Enero 2026 | 3| 
## 📋 Descripción

Este proyecto implementa una suite completa de tests unitarios para un pipeline básico de procesamiento de datos de ventas. El objetivo es demostrar la importancia del testing en pipelines de datos y enseñar las mejores prácticas para detectar errores comunes.

## 🎯 Objetivos de Aprendizaje

- Comprender la importancia del testing en pipelines de datos
- Identificar tipos comunes de errores en pipelines
- Implementar tests unitarios efectivos
- Validar calidad de datos
- Manejar edge cases y errores de forma robusta

## 📁 Estructura del Proyecto

```
.
├── ventas_pipeline.py          # Módulo principal con las funciones
├── test_ventas_pipeline.py     # Suite completa de tests
└── README.md                    # Este archivo
```

## 🚀 Instalación y Ejecución

### Requisitos

- Python 3.7+
- No requiere dependencias externas

### Ejecutar los Tests

```bash
python test_ventas_pipeline.py
```

### Salida Esperada

```
============================================================
🚀 EJECUTANDO SUITE DE TESTS - PIPELINE DE VENTAS
============================================================

🧪 Test 1: Cálculo básico de totales
   ✅ Totales calculados correctamente

🧪 Test 2: Lista vacía
   ✅ Lista vacía manejada correctamente

... (más tests)

============================================================
📊 RESUMEN DE RESULTADOS
============================================================
✅ Tests exitosos: 14/14
❌ Tests fallidos: 0/14

🎉 ¡TODOS LOS TESTS PASARON!
============================================================
```

## 📚 Funciones Principales

### `calcular_total_ventas(ventas)`

Calcula el total de ventas por producto.

**Parámetros:**
- `ventas` (list): Lista de diccionarios con formato:
  ```python
  {'producto': str, 'cantidad': int/float, 'precio': int/float}
  ```

**Retorna:**
- `dict`: Diccionario con totales por producto

**Ejemplo:**
```python
ventas = [
    {'producto': 'A', 'cantidad': 2, 'precio': 10},
    {'producto': 'B', 'cantidad': 1, 'precio': 20},
    {'producto': 'A', 'cantidad': 3, 'precio': 10}
]

resultado = calcular_total_ventas(ventas)
# {'A': 50, 'B': 20}
```

### `validar_venta(venta)`

Valida el formato y contenido de una venta.

**Retorna:**
- `tuple`: (es_valida: bool, mensaje_error: str)

### `calcular_total_ventas_seguro(ventas)`

Versión mejorada con validación y reporte de errores.

**Retorna:**
- `dict`: `{'totales': dict, 'errores': list}`

## 🧪 Tests Implementados

### 1. **Test Básico de Cálculo**
- Verifica el cálculo correcto con múltiples productos
- Valida la acumulación de ventas del mismo producto

### 2. **Test de Edge Cases**
- Lista vacía
- Un solo producto
- Múltiples transacciones del mismo producto

### 3. **Test de Tipos de Datos**
- Precios decimales
- Cantidades grandes
- Precio cero (productos gratis)

### 4. **Test de Validación**
- Campos requeridos
- Cantidades negativas
- Precios negativos
- Tipos de datos incorrectos

### 5. **Test de Robustez**
- Entrada inválida (no-lista)
- Nombres de productos con caracteres especiales
- Manejo de errores mixtos (datos válidos e inválidos)

## ❓ ¿Por qué es Importante Testear Pipelines de Datos?

### 1. **Calidad de Datos**
Los datos incorrectos propagados a través de un pipeline pueden resultar en:
- Decisiones de negocio erróneas
- Reportes incorrectos
- Pérdida de confianza en los datos
- Problemas legales o de cumplimiento

### 2. **Detección Temprana de Errores**
Los tests permiten identificar problemas antes de que lleguen a producción:
- Errores de lógica en transformaciones
- Cambios inesperados en formato de datos
- Inconsistencias en agregaciones

### 3. **Documentación Viva**
Los tests sirven como documentación ejecutable que muestra:
- Cómo usar las funciones
- Qué casos de uso están soportados
- Comportamiento esperado en edge cases

### 4. **Confianza en Refactorización**
Con una buena cobertura de tests, puedes:
- Optimizar código sin miedo a romper funcionalidad
- Actualizar dependencias con seguridad
- Mejorar la arquitectura gradualmente

## 🐛 Tipos Comunes de Errores en Pipelines

### 1. **Errores de Esquema**
```python
# ❌ Error: Campo faltante
venta = {'producto': 'A', 'cantidad': 2}  # Falta 'precio'

# ✅ Detectado por: test_validar_venta_sin_producto()
```

### 2. **Errores de Tipo de Datos**
```python
# ❌ Error: Tipo incorrecto
venta = {'producto': 'A', 'cantidad': '2', 'precio': 10}  # cantidad es string

# ✅ Detectado por: validaciones de tipo
```

### 3. **Errores de Valores**
```python
# ❌ Error: Valores inválidos
venta = {'producto': 'A', 'cantidad': -5, 'precio': 10}  # cantidad negativa

# ✅ Detectado por: test_validar_cantidad_negativa()
```

### 4. **Errores de Agregación**
```python
# ❌ Error: No acumula correctamente
# Si se sobrescribe en vez de acumular

# ✅ Detectado por: test_multiples_transacciones_mismo_producto()
```

### 5. **Errores de Edge Cases**
```python
# ❌ Error: No maneja lista vacía
# Si falla con []

# ✅ Detectado por: test_lista_vacia()
```

### 6. **Errores de Precisión Numérica**
```python
# ❌ Error: Pérdida de precisión con decimales
# Redondeos incorrectos

# ✅ Detectado por: test_precios_decimales()
```

## 🔍 Cómo Detectar Errores con Tests

### Estrategia de Testing

1. **Tests de Caso Feliz (Happy Path)**
   - Datos normales y esperados
   - Flujo estándar del negocio

2. **Tests de Edge Cases**
   - Valores límite (0, vacíos, muy grandes)
   - Casos especiales del dominio

3. **Tests de Validación**
   - Datos inválidos
   - Formatos incorrectos
   - Valores fuera de rango

4. **Tests de Integración**
   - Combinación de condiciones
   - Datos válidos e inválidos mezclados

### Ejemplo de Estrategia Completa

```python
# 1. Happy Path
def test_calculo_totales_basico():
    ventas = [{'producto': 'A', 'cantidad': 2, 'precio': 10}]
    assert calcular_total_ventas(ventas)['A'] == 20

# 2. Edge Case
def test_lista_vacia():
    assert calcular_total_ventas([]) == {}

# 3. Validación
def test_cantidad_negativa():
    venta = {'producto': 'A', 'cantidad': -1, 'precio': 10}
    es_valida, _ = validar_venta(venta)
    assert es_valida == False

# 4. Integración
def test_datos_mixtos():
    ventas = [
        {'producto': 'A', 'cantidad': 2, 'precio': 10},  # válido
        {'producto': 'B', 'cantidad': -1, 'precio': 10}  # inválido
    ]
    resultado = calcular_total_ventas_seguro(ventas)
    assert 'A' in resultado['totales']
    assert len(resultado['errores']) == 1
```

## 🎓 Mejores Prácticas

### 1. **Principio AAA (Arrange-Act-Assert)**
```python
def test_ejemplo():
    # Arrange: Preparar datos
    ventas = [{'producto': 'A', 'cantidad': 2, 'precio': 10}]
    
    # Act: Ejecutar la función
    resultado = calcular_total_ventas(ventas)
    
    # Assert: Verificar resultado
    assert resultado['A'] == 20
```

### 2. **Un Assert por Concepto**
```python
# ❌ Mal: Múltiples conceptos en un test
def test_todo():
    assert resultado['A'] == 20
    assert resultado == {}  # Concepto diferente
    
# ✅ Bien: Un concepto por test
def test_calculo_correcto():
    assert resultado['A'] == 20

def test_lista_vacia():
    assert resultado == {}
```

### 3. **Mensajes de Error Descriptivos**
```python
# ❌ Mal
assert resultado['A'] == 20

# ✅ Bien
assert resultado['A'] == 20, f"Producto A: expected 20, got {resultado['A']}"
```

### 4. **Tests Independientes**
Cada test debe poder ejecutarse de forma independiente y en cualquier orden.

### 5. **Nombres Descriptivos**
```python
# ❌ Mal
def test1():
    ...

# ✅ Bien
def test_calculo_totales_basico():
    ...
```

## 📊 Cobertura de Tests

Esta suite cubre:

- ✅ Casos de uso normales
- ✅ Edge cases (vacío, único elemento, múltiples)
- ✅ Validación de datos
- ✅ Manejo de errores
- ✅ Tipos de datos variados
- ✅ Valores límite

## 🔄 Extensiones Sugeridas

1. **Tests de Performance**
   - Medir tiempo de ejecución con grandes volúmenes
   - Detectar degradación de rendimiento

2. **Tests de Concurrencia**
   - Verificar thread-safety si aplica
   - Tests de acceso simultáneo

3. **Property-based Testing**
   - Usar frameworks como Hypothesis
   - Generar casos de prueba automáticamente

4. **Tests de Integración**
   - Conectar con bases de datos reales
   - Probar el pipeline completo end-to-end

## 🤝 Contribuciones

Este es un proyecto educativo. Algunas ideas para mejorar:

1. Agregar tests parametrizados
2. Implementar mocks para dependencias externas
3. Agregar coverage reports
4. Implementar CI/CD
5. Agregar tests de regresión

# Evidencia Test
![evidencia](imagen.png)

## 📝 Licencia

Proyecto educativo de código abierto.

---


