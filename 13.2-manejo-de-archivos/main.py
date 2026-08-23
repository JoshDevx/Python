

# open(nombre, modo)
# R (read) Lectura 
# W (write) Escritura
# X (crea archivo nuevo) 

"""
try:
    f = open("archivo.txt", "r") # Abrir el arhivo en modo de lectura
    print(f.readline()) # Leer la primera linea
    f.close() # Cerrar el archivo
except FileNotFoundError:
    print("No se encontro el archivo")
"""
# Podemos usar with para no tener que cerrar el archivo manualmente
try:
    with open("archivo.txt", "r", encoding="utf-8") as f: # Abrir el arhivo en modo de lectura
        print(f.readline()) # Leer la primera linea
        print(f.readline()) 
except FileNotFoundError:
    print("No se encontro el archivo")


try:
    with open("archivo.txt", "w") as f: # Escritura
        f.write("Hola mundo desde write en el with") # Leer la primera linea
    with open("archivo.txt", "r", encoding="utf-8") as f: # Abrir el arhivo en modo de lectura
            print(f.readline())
except FileNotFoundError:
    print("No se encontro el archivo")

try:
    with open("archivo.txt", "a") as f: # append
        f.write("\nHola mundo desde write en el with") # Leer la primera linea
    with open("archivo.txt", "r", encoding="utf-8") as f: # Abrir el arhivo en modo de lectura
            print(f.read()) # leer todo el archivo
except FileNotFoundError:
    print("No se encontro el archivo")


