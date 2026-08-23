try:
    numero = 10 / 0
except ZeroDivisionError:
    print("No se puede divir por cero")


try:
    print(c)
except NameError:
    print("Esta variable no a sido definida")
finally:
    print("Esto sera ejecutado, siendo o no exitoso el bloque ")