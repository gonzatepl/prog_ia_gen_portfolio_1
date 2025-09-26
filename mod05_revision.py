def calcular_suma(numeros):
    """Calcula la suma de todos los números en la lista."""
    total = 0
    for numero in numeros:
        total += numero
    return total

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números."""
    if not numeros:  # Manejo de lista vacía
        return 0
    return calcular_suma(numeros) / len(numeros)