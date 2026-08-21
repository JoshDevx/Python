"""
Un namespace es literalmente una tabla que mapea nombres a objetos. 
Cuando escribes x = 5, Python guarda en algún namespace la entrada "x" → 5.
"""

x = 5
nombre = "Ana"

print(globals())  # muestra el namespace global (verás 'x': 5, 'nombre': 'Ana' entre otras cosas)

def mi_funcion():
    y = 10
    print(locals())  # {'y': 10}  ← el namespace local de esta función

mi_funcion()

#----------
#Los objetos también tienen su namespace
#ana = User("Ana", 28, "ana@mail.com")
#print(ana.__dict__)  # {'name': 'Ana', 'age': 28, 'email': 'ana@mail.com'}

"""
Ese __dict__ es el namespace del objeto. Cuando escribes self.name = name, literalmente estás agregando una entrada a ese diccionario. 
Los atributos de un objeto en Python son, por debajo, un dict
"""

"""
SCOPE
El scope es la región del código donde un nombre es accesible. 
Python busca los nombres siguiendo un orden llamado LEGB:
Nivel	    Qué es
L ocal	    Dentro de la función actual
E nclosing  En la función que la contiene (si está anidada)
G lobal	    A nivel del archivo/módulo
B uilt-in	Lo que Python trae de fábrica (print, len, int...)
"""

x = "global"

def funcion():
    x = "local"
    print(x)   # local  ← encuentra el local primero, ignora el global

funcion()
print(x)       # global  ← el de afuera nunca cambió


print("\n---")

# Caso A
x = 10
def f():
    x = 20
    print(x)
f()
print(x)

# Caso B
lista = [1, 2]
def g():
    lista.append(3)
g()
print(lista)

# Caso C
numero = 5
def h():
    print(numero)
    numero = 6
h()