def filter_multiples(numbers):
    """
    Filtra una lista de números, manteniendo solo los múltiplos de 2 o 3.
    Args:
        numbers: Lista de números enteros
    Returns:
        Lista filtrada conteniendo solo múltiplos de 2 o 3
    """
    filtered_numbers = []
    for num in range(len(numbers)):
        if numbers[num] % 2 == 0 or numbers[num] % 3 == 0:
            filtered_numbers.append(numbers[num])
    return filtered_numbers