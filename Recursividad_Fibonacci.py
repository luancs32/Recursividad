def calcular_factorial(n):
    # 1. Caso Base: El factorial de 0 o 1 es 1.
    # Si no ponemos esto, la función se ejecutaría infinitamente hacia negativos.
    if n == 0 or n == 1:
        return 1
    
    # 2. Llamada Recursiva: n multiplicado por el factorial del número anterior.
    return n * calcular_factorial(n - 1)

# Bloque principal para probar el programa
if __name__ == "__main__":
    numero = 5
    resultado = calcular_factorial(numero)
    print(f"El factorial de {numero} es: {resultado}")