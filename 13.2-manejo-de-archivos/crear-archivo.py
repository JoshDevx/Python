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