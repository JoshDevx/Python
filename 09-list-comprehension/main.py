# forma mas larga

numeros = [1, 2, 3, 4, 5]
cuadrados = []

for n in numeros:
    cuadrados.append(n ** 2)

print(cuadrados)  # [1, 4, 9, 16, 25]

# Misma LOGICA -  USANDO LIST COMPREHENSION
cuadrados = [n ** 2 for n in numeros]
print(cuadrados)

#ESTRUCTURA GENERAL
"""
[expresion for elemento in iterable]
"elevar al cuadrado n, por cada n en numeros".
"""

print("Practica")

users = [
    {"name": "Ana", "age": "28", "email": "ana@mail.com"},
    {"name": "Luis", "age": "17", "email": "luis@mail.com"},
    {"name": "Carla", "age": "35", "email": "carla@mail.com"},
    {"name": "Beto", "age": "15", "email": "beto@mail.com"},
]

emails = [email["email"] for email in users]
print(emails)

mayores = [name["name"] for name in users if int(name["age"]) > 18]
print(mayores)

solo_contacto = [{user["name"], user["email"]} for user in users]
print(solo_contacto)

directorio = {n["name"]: n["email"] for n in users}
print(directorio)