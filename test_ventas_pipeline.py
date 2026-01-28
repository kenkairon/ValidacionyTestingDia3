"""
Suite de Tests para Pipeline de Ventas
Tests unitarios exhaustivos para validar el correcto funcionamiento
"""

import sys
from ventas_pipeline import (
    calcular_total_ventas,
    validar_venta,
    calcular_total_ventas_seguro
)


def test_calculo_totales_basico():
    """Test básico: calcula correctamente totales con múltiples productos"""
    print("\n🧪 Test 1: Cálculo básico de totales")
    
    ventas = [
        {'producto': 'A', 'cantidad': 2, 'precio': 10},
        {'producto': 'B', 'cantidad': 1, 'precio': 20},
        {'producto': 'A', 'cantidad': 3, 'precio': 10}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['A'] == 50, f"Producto A: expected 50, got {resultado['A']}"
    assert resultado['B'] == 20, f"Producto B: expected 20, got {resultado['B']}"
    assert len(resultado) == 2, f"Expected 2 productos, got {len(resultado)}"
    
    print("   ✅ Totales calculados correctamente")


def test_lista_vacia():
    """Test edge case: lista vacía debe retornar diccionario vacío"""
    print("\n🧪 Test 2: Lista vacía")
    
    resultado = calcular_total_ventas([])
    
    assert resultado == {}, f"Expected {{}}, got {resultado}"
    assert len(resultado) == 0, "El diccionario debe estar vacío"
    
    print("   ✅ Lista vacía manejada correctamente")


def test_un_solo_producto():
    """Test: ventas de un solo producto"""
    print("\n🧪 Test 3: Un solo producto")
    
    ventas = [
        {'producto': 'Laptop', 'cantidad': 5, 'precio': 1000}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['Laptop'] == 5000, f"Expected 5000, got {resultado['Laptop']}"
    assert len(resultado) == 1, "Solo debe haber un producto"
    
    print("   ✅ Producto único calculado correctamente")


def test_precios_decimales():
    """Test: manejo correcto de precios decimales"""
    print("\n🧪 Test 4: Precios decimales")
    
    ventas = [
        {'producto': 'Pan', 'cantidad': 3, 'precio': 2.50},
        {'producto': 'Pan', 'cantidad': 2, 'precio': 2.50}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['Pan'] == 12.50, f"Expected 12.50, got {resultado['Pan']}"
    
    print("   ✅ Decimales manejados correctamente")


def test_cantidades_grandes():
    """Test: manejo de cantidades y precios grandes"""
    print("\n🧪 Test 5: Números grandes")
    
    ventas = [
        {'producto': 'Server', 'cantidad': 100, 'precio': 50000}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['Server'] == 5000000, f"Expected 5000000, got {resultado['Server']}"
    
    print("   ✅ Números grandes calculados correctamente")


def test_multiples_transacciones_mismo_producto():
    """Test: acumulación correcta de múltiples ventas del mismo producto"""
    print("\n🧪 Test 6: Acumulación de ventas")
    
    ventas = [
        {'producto': 'Mouse', 'cantidad': 1, 'precio': 15},
        {'producto': 'Mouse', 'cantidad': 2, 'precio': 15},
        {'producto': 'Mouse', 'cantidad': 1, 'precio': 15},
        {'producto': 'Mouse', 'cantidad': 3, 'precio': 15}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['Mouse'] == 105, f"Expected 105, got {resultado['Mouse']}"
    
    print("   ✅ Acumulación correcta de ventas múltiples")


def test_validar_venta_correcta():
    """Test: validación de venta correcta"""
    print("\n🧪 Test 7: Validación de venta correcta")
    
    venta = {'producto': 'Test', 'cantidad': 1, 'precio': 10}
    es_valida, mensaje = validar_venta(venta)
    
    assert es_valida == True, "La venta válida debe ser aceptada"
    assert mensaje == "", "No debe haber mensaje de error"
    
    print("   ✅ Validación correcta de venta válida")


def test_validar_venta_sin_producto():
    """Test: validación detecta falta de campo producto"""
    print("\n🧪 Test 8: Validación - falta producto")
    
    venta = {'cantidad': 1, 'precio': 10}
    es_valida, mensaje = validar_venta(venta)
    
    assert es_valida == False, "Debe rechazar venta sin producto"
    assert "producto" in mensaje, "El mensaje debe mencionar el campo faltante"
    
    print("   ✅ Detecta falta de campo producto")


def test_validar_cantidad_negativa():
    """Test: validación rechaza cantidades negativas"""
    print("\n🧪 Test 9: Validación - cantidad negativa")
    
    venta = {'producto': 'Test', 'cantidad': -5, 'precio': 10}
    es_valida, mensaje = validar_venta(venta)
    
    assert es_valida == False, "Debe rechazar cantidad negativa"
    assert "cantidad" in mensaje.lower(), "El mensaje debe mencionar cantidad"
    
    print("   ✅ Rechaza cantidades negativas")


def test_validar_precio_negativo():
    """Test: validación rechaza precios negativos"""
    print("\n🧪 Test 10: Validación - precio negativo")
    
    venta = {'producto': 'Test', 'cantidad': 1, 'precio': -10}
    es_valida, mensaje = validar_venta(venta)
    
    assert es_valida == False, "Debe rechazar precio negativo"
    assert "precio" in mensaje.lower(), "El mensaje debe mencionar precio"
    
    print("   ✅ Rechaza precios negativos")


def test_calculo_seguro_con_errores():
    """Test: función segura procesa datos válidos e identifica errores"""
    print("\n🧪 Test 11: Procesamiento seguro con errores")
    
    ventas = [
        {'producto': 'A', 'cantidad': 2, 'precio': 10},  # Válida
        {'producto': 'B', 'cantidad': -1, 'precio': 20},  # Inválida: cantidad negativa
        {'producto': 'C', 'cantidad': 3, 'precio': 15},  # Válida
        {'cantidad': 1, 'precio': 5}  # Inválida: falta producto
    ]
    
    resultado = calcular_total_ventas_seguro(ventas)
    
    assert resultado['totales']['A'] == 20, "Producto A debe calcularse correctamente"
    assert resultado['totales']['C'] == 45, "Producto C debe calcularse correctamente"
    assert 'B' not in resultado['totales'], "Producto B no debe incluirse (dato inválido)"
    assert len(resultado['errores']) == 2, f"Debe haber 2 errores, hay {len(resultado['errores'])}"
    
    print("   ✅ Procesamiento seguro funciona correctamente")


def test_calculo_seguro_entrada_invalida():
    """Test: función segura maneja entrada no-lista"""
    print("\n🧪 Test 12: Entrada inválida (no-lista)")
    
    resultado = calcular_total_ventas_seguro("no es una lista")
    
    assert resultado['totales'] == {}, "Totales debe estar vacío"
    assert len(resultado['errores']) > 0, "Debe reportar error"
    
    print("   ✅ Maneja entrada inválida correctamente")


def test_precio_cero():
    """Test: permite precio cero (productos gratis/promociones)"""
    print("\n🧪 Test 13: Precio cero")
    
    ventas = [
        {'producto': 'Muestra', 'cantidad': 10, 'precio': 0}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert resultado['Muestra'] == 0, "Precio cero debe ser válido"
    
    print("   ✅ Precio cero manejado correctamente")


def test_nombres_productos_especiales():
    """Test: maneja nombres de productos con caracteres especiales"""
    print("\n🧪 Test 14: Nombres de productos especiales")
    
    ventas = [
        {'producto': 'Café Premium', 'cantidad': 2, 'precio': 5.99},
        {'producto': 'Product-123', 'cantidad': 1, 'precio': 10},
        {'producto': 'Item_Special', 'cantidad': 3, 'precio': 7.50}
    ]
    
    resultado = calcular_total_ventas(ventas)
    
    assert 'Café Premium' in resultado, "Debe soportar caracteres especiales"
    assert 'Product-123' in resultado, "Debe soportar guiones"
    assert 'Item_Special' in resultado, "Debe soportar guiones bajos"
    
    print("   ✅ Nombres especiales manejados correctamente")


def ejecutar_todos_los_tests():
    """Ejecuta todos los tests de la suite"""
    print("=" * 60)
    print("🚀 EJECUTANDO SUITE DE TESTS - PIPELINE DE VENTAS")
    print("=" * 60)
    
    tests = [
        test_calculo_totales_basico,
        test_lista_vacia,
        test_un_solo_producto,
        test_precios_decimales,
        test_cantidades_grandes,
        test_multiples_transacciones_mismo_producto,
        test_validar_venta_correcta,
        test_validar_venta_sin_producto,
        test_validar_cantidad_negativa,
        test_validar_precio_negativo,
        test_calculo_seguro_con_errores,
        test_calculo_seguro_entrada_invalida,
        test_precio_cero,
        test_nombres_productos_especiales
    ]
    
    tests_exitosos = 0
    tests_fallidos = 0
    
    for test in tests:
        try:
            test()
            tests_exitosos += 1
        except AssertionError as e:
            tests_fallidos += 1
            print(f"   ❌ FALLO: {e}")
        except Exception as e:
            tests_fallidos += 1
            print(f"   ❌ ERROR: {e}")
    
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE RESULTADOS")
    print("=" * 60)
    print(f"✅ Tests exitosos: {tests_exitosos}/{len(tests)}")
    print(f"❌ Tests fallidos: {tests_fallidos}/{len(tests)}")
    
    if tests_fallidos == 0:
        print("\n🎉 ¡TODOS LOS TESTS PASARON!")
        print("=" * 60)
        return 0
    else:
        print(f"\n⚠️  {tests_fallidos} test(s) fallaron")
        print("=" * 60)
        return 1


if __name__ == "__main__":
    exit_code = ejecutar_todos_los_tests()
    sys.exit(exit_code)
