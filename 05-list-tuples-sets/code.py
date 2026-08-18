# Creación de la lista
lista = ["Joshua", "Mer", "Jayden", "Janelly"]

# Métodos para agregar
lista.append("Carlos")       # Añade "Carlos" al final de la lista
lista.insert(1, "Ana")       # Inserta "Ana" en la posición 1 (desplaza a los demás)
lista.extend(["Luis", "Valentino"]) # Añade múltiples elementos al final

# Métodos para eliminar
lista.remove("Joshua")       # Elimina la primera aparición de "Joshua"
ultimo = lista.pop()         # Elimina y guarda el último elemento ("Mía")
lista.clear()                # Vacía la lista por completo (la deja como [])

# Otros métodos útiles
lista = ["Joshua", "Mer", "Jayden", "Janelly"] # Restauramos la lista
lista.sort()                 # Ordena la lista alfabéticamente
lista.reverse()              # Invierte el orden actual de la lista

# Creación de la tupla
tupla = ("Joshua", "Mer", "Jayden", "Janelly")

# Como no se pueden modificar, NO tienen append, add ni remove.
# Solo tienen métodos de lectura y búsqueda:

conteo = tupla.count("Mer")     # Devuelve cuántas veces aparece "Mer" (en este caso, 1)
indice = tupla.index("Jayden")  # Devuelve la posición de "Jayden" (en este caso, 2)

# Creación del set
sets = {"Joshua", "Mer", "Jayden", "Janelly"}

# Métodos para agregar
sets.add("Carlos")           # Añade un nuevo elemento. Si ya existe, lo ignora.

# Métodos para eliminar
sets.remove("Mer")           # Elimina "Mer". (Si no existe, el programa dará error)
sets.discard("Pedro")        # Elimina "Pedro". (Si no existe, NO da error)
elemento_azar = sets.pop()   # Elimina y devuelve un elemento al azar (porque no tienen orden)
sets.clear()                 # Vacía el set por completo

# Operaciones de conjuntos (útiles si tienes varios sets)
set_amigos = {"Carlos", "Joshua", "Luis"}
sets = {"Joshua", "Mer", "Jayden", "Janelly"}

# Unión: Junta ambos sets sin duplicados
todos = sets.union(set_amigos) 

# Intersección: Muestra solo los elementos que están en AMBOS sets ("Joshua")
comunes = sets.intersection(set_amigos)

