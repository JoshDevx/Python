peliculas = {"Gladiadores", "GOT", "Troya", "Mr Robot"}

user_pelicula = input("Ingresa la pelicula a ver: ")

if user_pelicula in peliculas:
    print(f"La pelicula: {user_pelicula}, si esta disponible!")
else:
    print(f"La La pelicula: {user_pelicula}, No esta disponible :(")
