import sys

def add(a: float, b: float) -> float:
    """Retorna la suma de dos números."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Retorna la resta de dos números."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Retorna la multiplicación de dos números."""
    return a * b

def divide(a: float, b: float) -> float:
    """Retorna la división de dos números. Maneja la división por cero."""
    if b == 0:
        raise ValueError("Error: No se puede dividir por cero.")
    return a / b

def main():
    print("=== Calculadora CLI Profesional ===")
    print("Operaciones disponibles: +, -, *, /")
    print("Escribe 'salir' para terminar el programa.\n")

    while True:
        user_input = input("Ingresa una operación (ej. 5 + 3): ")
        
        if user_input.lower() == 'salir':
            print("Apagando calculadora...")
            sys.exit(0)

        parts = user_input.split()
        if len(parts) != 3:
            print("Formato inválido. Usa: [número] [operador] [número]")
            continue

        num1_str, operator, num2_str = parts

        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            print("Error: Por favor ingresa números válidos.")
            continue

        try:
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            else:
                print(f"Operador '{operator}' no reconocido.")
                continue

            print(f"Resultado: {result}\n")
        
        except ValueError as e:
            print(e)
            print()

if __name__ == "__main__":
    main()