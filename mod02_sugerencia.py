
# Mejorar la función factorial agregando validación de errores
def factorial(n):
    if not isinstance(n, int):
        return "Error: El valor ingresado no es un número entero"
    if n < 0:
        return "El factorial no está definido para números negativos"
    elif n == 0 or n == 1:
        return 1
    else:
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado
    
# Ejemplo de uso
numero = 5
print(f"El factorial de {numero} es: {factorial(numero)}")

# Prueba con un valor inválido
valor_invalido = -3         

print(f"El factorial de {valor_invalido} es: {factorial(valor_invalido)}")
valor_no_entero = 4.5
print(f"El factorial de {valor_no_entero} es: {factorial(valor_no_entero)}")    

# Ejemplo para entradas no numericas
valor_no_numerico = "texto"
print(f"El factorial de '{valor_no_numerico}' es: {factorial(valor_no_numerico)}")

