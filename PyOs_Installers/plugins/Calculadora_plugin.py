import re

def init(register, storage):
    """Plugin de Calculadora básica"""

    def calcular():
        """Calculadora: resuelve operaciones matemáticas (+, -, *, /)"""

        expresion = input("Ingresa la operación (ej: 2+3*4-5/2): ").strip()

        try:
            # Validar que solo haya números y operadores válidos
            if not re.match(r'^[0-9+\-*/(). ]+$', expresion):
                print("❌ Expresión inválida (solo números y + - * / ( )).")
                return

            # Evaluar la operación
            resultado = eval(expresion)
            print(f"✅ Resultado: {resultado}")

        except Exception as e:
            print(f"❌ Error al calcular: {e}")

    # Registrar comando
    register("Calc", calcular)
