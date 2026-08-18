# Sin destructuración
punto = (3, 4)
x = punto[0]
y = punto[1]

# Con destructuración
x, y = punto
print(x, y)  # 3 4

#con una funcion
def dividir(a, b):
    return a // b, a % b  # devuelve una tupla

cociente, resto = dividir(17, 5)
print(cociente, resto)  # 3 2

# Cuando no sabemos la cantidad de elementos
nombres = ["Ana", "Luis", "Carla", "Beto"]

primero, *resto = nombres
print(primero)  # Ana
print(resto)    # ['Luis', 'Carla', 'Beto']

*intermedios, ultimo = nombres
print(intermedios)  # ['Ana', 'Luis', 'Carla']
print(ultimo)        # Beto

print("Destructuracion de funciones")

def crear_user(name, age, email):
    return{"name": name, "age": age, "email": email}


datos = ("Joshua", 28, "jos@gamail.com")
user = crear_user(*datos) # desempaca la tupla en 3 argumentos posicionales
print(user)


datos_dict = {"name": "Luis", "age": 17, "email": "luis@mail.com"}
user2 = crear_user(**datos_dict)  # desempaca el dict en argumentos con nombre
print(user2)

print("practica")
users = [
    {"name": "Ana", "age": "28", "email": "ana@mail.com"},
    {"name": "Luis", "age": "17", "email": "luis@mail.com"},
]

for n in users:
    name, age, email = n.values()
    print(name, age, email)

def crear_user(name, age, email):
    return {"name": name, "age": age, "email": email}

print(crear_user(**users[0]))

primer_nombre, *nombres = [u["name"] for u in users]

print(nombres)