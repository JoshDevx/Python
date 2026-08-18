# Funcion sin nombre, de uso rapido y en una sola linea

cuadrado = lambda n: n**2

print(cuadrado(2))

"""
La estructura es: lambda parametros: expresion 
(y esa expresión se retorna automáticamente, sin return).
"""

users = [
    {"name": "Ana", "age": "15", "email": "ana@mail.com"},
    {"name": "Luis", "age": "17", "email": "luis@mail.com"},
    {"name": "Carla", "age": "35", "email": "carla@mail.com"},
]

# sorted necesita saber POR QUÉ ordenar. Se lo dices con key=
ordenados = sorted(users, key=lambda user: int(user["age"]))
print(ordenados)

# Filtra elementos de un iterable según una condición:
mayores = list(filter(lambda user: int(user["age"]) >= 18, users))

# Transforma cada elemento:
emails_mayusculas = list(map(lambda user: user["email"].upper(), users))

ordenados_name = sorted(users, key=lambda user: user["name"])
print(ordenados_name)

user_menores = {n["name"]: int(n["age"]) for n in users if int(n["age"]) < 18}
print(user_menores)

ordenados = sorted(users, key=lambda user: int(user["age"]), reverse=True)
print(ordenados)