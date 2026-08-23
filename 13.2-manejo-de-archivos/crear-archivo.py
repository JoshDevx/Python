"""

try:
    with open("secreto.txt", "r", encoding="utf-8") as f: # Abrir el arhivo en modo de lectura
        print(f.read()) # Leer la primera linea
except FileNotFoundError:
    open("secreto.txt", "x") # si no existe se crea
    print("No se encontro el archivo")

with open("secreto.txt", "w") as f:
    f.write("Primer secreto")
with open("secreto.txt", "r", encoding="utf-8") as f:
    print(f.read())
"""

a = 0
b = 0
resultado = None
try:
    a = int(input("Ingrese un numero: "))
    b = int(input("Ingrese un numero: "))
    if b == 4:
        raise Exception("No esta ´permitido el calculo por 4")
    resultado = a / b
    print(f"Resultado: {resultado}")
except ValueError:
    print("El valor que ingreso no es un numero valido")
except ZeroDivisionError:
    print("No esta permitido dividir por cero")
finally:
    print("print desde finally")

print(f"Resultado: {resultado}")