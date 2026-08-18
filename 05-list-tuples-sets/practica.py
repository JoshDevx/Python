print("1")
cultivos = ["Uva", "Mango", "Arándano"]

cultivos.append("Limón")
cultivos.insert(1, "Palta")
cultivos.remove("Uva")
cultivos.sort()

print(cultivos)

print("2")
credenciales = ("localhost", 5432, "admin", "password123")

credenciales.index("admin")

print("3")

equipo_backend = {"Joshua", "Ana", "Luis", "Mer"}
equipo_datos = {"Carlos", "Joshua", "Mer", "Pedro"}

ambos_equipos = equipo_backend.intersection(equipo_datos)
print(f"Usuarios que estan en ambos equipos: {ambos_equipos}")

user_unicos = equipo_datos.union(equipo_backend)
print(f"Usuarios unicos: {user_unicos}")

equipo_backend.add("Jayden")

print(f"Equipo Backend: {equipo_backend}")