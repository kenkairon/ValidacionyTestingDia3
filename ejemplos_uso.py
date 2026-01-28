"""
Ejemplos Prácticos de Uso del Pipeline de Ventas
Demostraciones de diferentes escenarios y casos de uso
"""

from ventas_pipeline import (
    calcular_total_ventas,
    calcular_total_ventas_seguro,
    validar_venta
)


def ejemplo_basico():
    """Ejemplo 1: Uso básico del pipeline"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 1: Uso Básico")
    print("="*60)
    
    ventas = [
        {'producto': 'Laptop', 'cantidad': 2, 'precio': 1000},
        {'producto': 'Mouse', 'cantidad': 5, 'precio': 25},
        {'producto': 'Teclado', 'cantidad': 3, 'precio': 50},
        {'producto': 'Laptop', 'cantidad': 1, 'precio': 1000}
    ]
    
    print("\n📦 Ventas del día:")
    for i, venta in enumerate(ventas, 1):
        total = venta['cantidad'] * venta['precio']
        print(f"  {i}. {venta['producto']}: {venta['cantidad']} × ${venta['precio']} = ${total}")
    
    resultado = calcular_total_ventas(ventas)
    
    print("\n💰 Totales por producto:")
    for producto, total in sorted(resultado.items()):
        print(f"  {producto}: ${total}")
    
    total_general = sum(resultado.values())
    print(f"\n🎯 Total general: ${total_general}")


def ejemplo_con_validacion():
    """Ejemplo 2: Procesamiento con validación de datos"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 2: Procesamiento con Validación")
    print("="*60)
    
    ventas = [
        {'producto': 'Monitor', 'cantidad': 2, 'precio': 300},      # Válida
        {'producto': 'Webcam', 'cantidad': -1, 'precio': 50},       # Inválida: cantidad negativa
        {'producto': 'Micrófono', 'cantidad': 3, 'precio': 100},    # Válida
        {'cantidad': 1, 'precio': 25},                              # Inválida: falta producto
        {'producto': 'Audífonos', 'cantidad': 4, 'precio': -20}     # Inválida: precio negativo
    ]
    
    print("\n🔍 Procesando ventas con validación...")
    
    resultado = calcular_total_ventas_seguro(ventas)
    
    print(f"\n✅ Ventas procesadas correctamente:")
    for producto, total in sorted(resultado['totales'].items()):
        print(f"  {producto}: ${total}")
    
    if resultado['errores']:
        print(f"\n❌ Errores encontrados ({len(resultado['errores'])}):")
        for error in resultado['errores']:
            print(f"  • {error}")
    
    print(f"\n📊 Estadísticas:")
    print(f"  Total procesado: ${sum(resultado['totales'].values())}")
    print(f"  Productos válidos: {len(resultado['totales'])}")
    print(f"  Ventas con errores: {len(resultado['errores'])}")


def ejemplo_validacion_individual():
    """Ejemplo 3: Validación individual de ventas"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 3: Validación Individual")
    print("="*60)
    
    ventas_a_validar = [
        {'producto': 'Tablet', 'cantidad': 1, 'precio': 500},
        {'producto': 'Funda', 'cantidad': 0, 'precio': 15},
        {'producto': 'Stylus'},
        {'producto': 'Cable', 'cantidad': 2, 'precio': 10}
    ]
    
    print("\n🔍 Validando ventas individuales...")
    
    for i, venta in enumerate(ventas_a_validar, 1):
        es_valida, mensaje = validar_venta(venta)
        
        if es_valida:
            print(f"\n  ✅ Venta {i}: VÁLIDA")
            print(f"     {venta}")
        else:
            print(f"\n  ❌ Venta {i}: INVÁLIDA")
            print(f"     {venta}")
            print(f"     Error: {mensaje}")


def ejemplo_reporte_tienda():
    """Ejemplo 4: Reporte de ventas de una tienda"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 4: Reporte de Tienda")
    print("="*60)
    
    ventas_semana = [
        # Lunes
        {'producto': 'Café', 'cantidad': 15, 'precio': 3.50},
        {'producto': 'Pan', 'cantidad': 20, 'precio': 2.00},
        {'producto': 'Leche', 'cantidad': 10, 'precio': 1.50},
        # Martes
        {'producto': 'Café', 'cantidad': 18, 'precio': 3.50},
        {'producto': 'Pan', 'cantidad': 25, 'precio': 2.00},
        {'producto': 'Jugo', 'cantidad': 8, 'precio': 2.50},
        # Miércoles
        {'producto': 'Café', 'cantidad': 12, 'precio': 3.50},
        {'producto': 'Pan', 'cantidad': 22, 'precio': 2.00},
        {'producto': 'Leche', 'cantidad': 15, 'precio': 1.50},
        {'producto': 'Jugo', 'cantidad': 10, 'precio': 2.50},
    ]
    
    print("\n📊 Procesando ventas de la semana...")
    
    totales = calcular_total_ventas(ventas_semana)
    
    # Ordenar por ventas (mayor a menor)
    productos_ordenados = sorted(totales.items(), key=lambda x: x[1], reverse=True)
    
    print("\n🏆 Ranking de Productos:")
    for i, (producto, total) in enumerate(productos_ordenados, 1):
        print(f"  {i}. {producto:15} ${total:>7.2f}")
    
    # Estadísticas
    total_ventas = sum(totales.values())
    promedio = total_ventas / len(totales)
    producto_top = productos_ordenados[0]
    
    print(f"\n📈 Estadísticas:")
    print(f"  Total de ventas: ${total_ventas:.2f}")
    print(f"  Promedio por producto: ${promedio:.2f}")
    print(f"  Producto más vendido: {producto_top[0]} (${producto_top[1]:.2f})")
    print(f"  Número de productos: {len(totales)}")


def ejemplo_comparacion_periodos():
    """Ejemplo 5: Comparación entre periodos"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 5: Comparación de Periodos")
    print("="*60)
    
    ventas_mes_anterior = [
        {'producto': 'Producto A', 'cantidad': 100, 'precio': 50},
        {'producto': 'Producto B', 'cantidad': 75, 'precio': 30},
        {'producto': 'Producto C', 'cantidad': 50, 'precio': 20}
    ]
    
    ventas_mes_actual = [
        {'producto': 'Producto A', 'cantidad': 120, 'precio': 50},
        {'producto': 'Producto B', 'cantidad': 60, 'precio': 30},
        {'producto': 'Producto C', 'cantidad': 80, 'precio': 20}
    ]
    
    totales_anterior = calcular_total_ventas(ventas_mes_anterior)
    totales_actual = calcular_total_ventas(ventas_mes_actual)
    
    print("\n📊 Comparación Mes Anterior vs Mes Actual:")
    print(f"\n{'Producto':<15} {'Anterior':>10} {'Actual':>10} {'Cambio':>10} {'%':>8}")
    print("-" * 60)
    
    for producto in totales_actual.keys():
        anterior = totales_anterior.get(producto, 0)
        actual = totales_actual[producto]
        cambio = actual - anterior
        porcentaje = ((actual - anterior) / anterior * 100) if anterior > 0 else 0
        
        simbolo = "📈" if cambio > 0 else "📉" if cambio < 0 else "➡️"
        
        print(f"{producto:<15} ${anterior:>9.2f} ${actual:>9.2f} ${cambio:>9.2f} {porcentaje:>7.1f}% {simbolo}")
    
    total_anterior = sum(totales_anterior.values())
    total_actual = sum(totales_actual.values())
    cambio_total = total_actual - total_anterior
    porcentaje_total = (cambio_total / total_anterior * 100) if total_anterior > 0 else 0
    
    print("-" * 60)
    print(f"{'TOTAL':<15} ${total_anterior:>9.2f} ${total_actual:>9.2f} ${cambio_total:>9.2f} {porcentaje_total:>7.1f}%")


def ejemplo_datos_reales():
    """Ejemplo 6: Simulación con datos más realistas"""
    print("\n" + "="*60)
    print("📝 EJEMPLO 6: Datos Realistas - Tienda de Electrónica")
    print("="*60)
    
    ventas_dia = [
        {'producto': 'iPhone 14', 'cantidad': 3, 'precio': 999.99},
        {'producto': 'AirPods Pro', 'cantidad': 5, 'precio': 249.99},
        {'producto': 'MacBook Air', 'cantidad': 2, 'precio': 1199.99},
        {'producto': 'Apple Watch', 'cantidad': 4, 'precio': 399.99},
        {'producto': 'Cable USB-C', 'cantidad': 15, 'precio': 19.99},
        {'producto': 'Funda iPhone', 'cantidad': 8, 'precio': 29.99},
        {'producto': 'AirPods Pro', 'cantidad': 3, 'precio': 249.99},
        {'producto': 'iPad Air', 'cantidad': 2, 'precio': 599.99},
        {'producto': 'Magic Mouse', 'cantidad': 6, 'precio': 79.99}
    ]
    
    print("\n💼 Procesando ventas del día...")
    
    totales = calcular_total_ventas(ventas_dia)
    
    # Clasificar productos por rango de precio
    productos_premium = {}
    productos_accesorios = {}
    
    for producto, total in totales.items():
        if total >= 1000:
            productos_premium[producto] = total
        else:
            productos_accesorios[producto] = total
    
    print("\n🌟 Productos Premium (>$1000):")
    for producto, total in sorted(productos_premium.items(), key=lambda x: x[1], reverse=True):
        print(f"  {producto:<20} ${total:>10.2f}")
    
    print("\n🔧 Accesorios y Otros (<$1000):")
    for producto, total in sorted(productos_accesorios.items(), key=lambda x: x[1], reverse=True):
        print(f"  {producto:<20} ${total:>10.2f}")
    
    total_premium = sum(productos_premium.values())
    total_accesorios = sum(productos_accesorios.values())
    total_general = total_premium + total_accesorios
    
    print(f"\n💰 Resumen Financiero:")
    print(f"  Ventas Premium: ${total_premium:,.2f} ({total_premium/total_general*100:.1f}%)")
    print(f"  Ventas Accesorios: ${total_accesorios:,.2f} ({total_accesorios/total_general*100:.1f}%)")
    print(f"  TOTAL DEL DÍA: ${total_general:,.2f}")


def ejecutar_todos_los_ejemplos():
    """Ejecuta todos los ejemplos"""
    print("\n" + "🎯" * 30)
    print("     EJEMPLOS PRÁCTICOS - PIPELINE DE VENTAS")
    print("🎯" * 30)
    
    ejemplo_basico()
    ejemplo_con_validacion()
    ejemplo_validacion_individual()
    ejemplo_reporte_tienda()
    ejemplo_comparacion_periodos()
    ejemplo_datos_reales()
    
    print("\n" + "🎯" * 30)
    print("     FIN DE LOS EJEMPLOS")
    print("🎯" * 30 + "\n")


if __name__ == "__main__":
    ejecutar_todos_los_ejemplos()
