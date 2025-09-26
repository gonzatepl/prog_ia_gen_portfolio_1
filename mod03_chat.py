def es_primo(n):
    """Verifica si un número es primo"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def obtener_primos(numeros):
    """
    Toma una lista de números y devuelve una lista con solo los números primos
    """
    return [num for num in numeros if es_primo(num)]

def test_obtener_primos():
    """Test unitario para la función obtener_primos"""
    # Caso de prueba 1: lista con números mixtos
    assert obtener_primos([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [2, 3, 5, 7]
    
    # Caso de prueba 2: lista vacía
    assert obtener_primos([]) == []
    
    # Caso de prueba 3: lista sin números primos
    assert obtener_primos([1, 4, 6, 8, 9]) == []
    
    # Caso de prueba 4: lista solo con números primos
    assert obtener_primos([2, 3, 5, 7, 11, 13]) == [2, 3, 5, 7, 11, 13]