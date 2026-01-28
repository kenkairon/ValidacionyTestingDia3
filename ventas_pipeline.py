"""
Módulo de Pipeline de Ventas
Funciones para procesar y calcular totales de ventas por producto
"""


def calcular_total_ventas(ventas):
    """
    Calcula el total de ventas por producto
    
    Args:
        ventas (list): Lista de diccionarios con 'producto', 'cantidad' y 'precio'
        
    Returns:
        dict: Diccionario con totales por producto
        
    Example:
        >>> ventas = [
        ...     {'producto': 'A', 'cantidad': 2, 'precio': 10},
        ...     {'producto': 'A', 'cantidad': 1, 'precio': 10}
        ... ]
        >>> calcular_total_ventas(ventas)
        {'A': 30}
    """
    totales = {}
    for venta in ventas:
        producto = venta['producto']
        cantidad = venta['cantidad']
        precio = venta['precio']
        totales[producto] = totales.get(producto, 0) + (cantidad * precio)
    return totales


def validar_venta(venta):
    """
    Valida que una venta tenga el formato correcto
    
    Args:
        venta (dict): Diccionario con datos de venta
        
    Returns:
        tuple: (es_valida, mensaje_error)
    """
    if not isinstance(venta, dict):
        return False, "La venta debe ser un diccionario"
    
    campos_requeridos = ['producto', 'cantidad', 'precio']
    for campo in campos_requeridos:
        if campo not in venta:
            return False, f"Falta el campo requerido: {campo}"
    
    if not isinstance(venta['cantidad'], (int, float)) or venta['cantidad'] <= 0:
        return False, "La cantidad debe ser un número positivo"
    
    if not isinstance(venta['precio'], (int, float)) or venta['precio'] < 0:
        return False, "El precio debe ser un número no negativo"
    
    return True, ""


def calcular_total_ventas_seguro(ventas):
    """
    Versión mejorada de calcular_total_ventas con validación
    
    Args:
        ventas (list): Lista de diccionarios con 'producto', 'cantidad' y 'precio'
        
    Returns:
        dict: Diccionario con totales por producto y errores encontrados
    """
    totales = {}
    errores = []
    
    if not isinstance(ventas, list):
        return {'totales': {}, 'errores': ['Las ventas deben ser una lista']}
    
    for idx, venta in enumerate(ventas):
        es_valida, mensaje = validar_venta(venta)
        if not es_valida:
            errores.append(f"Venta {idx}: {mensaje}")
            continue
        
        producto = venta['producto']
        cantidad = venta['cantidad']
        precio = venta['precio']
        totales[producto] = totales.get(producto, 0) + (cantidad * precio)
    
    return {'totales': totales, 'errores': errores}
