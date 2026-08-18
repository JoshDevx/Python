"""
    *args — argumentos posicionales "extra"
    Sirve cuando no sabes cuántos argumentos te van a mandar. 
    Python los agrupa todos en una tupla.
    Le estás diciendo a Python: "agarra todos los 
    argumentos posicionales que me manden y guárdalos en una tupla llamada args".
"""

def sumar(*args):
    print(args)
    return sum(args)

print(sumar(1,2,3,45))

"""
    **kwargs — argumentos con nombre "extra"
    Igual, pero para argumentos con nombre 
    (clave=valor). Python los agrupa en un diccionario.
"""

def crear_perfil(**kwargs):
    print(kwargs)  # es un dict

crear_perfil(name="Ana", age=28, email="ana@mail.com")
# {'name': 'Ana', 'age': 28, 'email': 'ana@mail.com'}

"""
Combinando todo: parámetros normales + *args + **kwargs

El orden importa, siempre va así:
"""
def registrar(nombre, *args, **kwargs):
    print("Nombre:", nombre)
    print("Extra posicional:", args)
    print("Extra con nombre:", kwargs)

registrar("Ana", "dato1", "dato2", edad=28, email="ana@mail.com")
# Nombre: Ana
# Extra posicional: ('dato1', 'dato2')
# Extra con nombre: {'edad': 28, 'email': 'ana@mail.com'}


print("\n--------")

users = [
    {"name": "Ana", "age": "15", "email": "ana@mail.com"},
    {"name": "Luis", "age": "17", "email": "luis@mail.com"},
    {"name": "Carla", "age": "35", "email": "carla@mail.com"},
]

def imprimir_datos(*args):
    for i in args:
        print(i)


imprimir_datos("Ana", "Luis", "Carla")


def crear_user(**kwargs):
    return kwargs


print(crear_user(**users[0]))
print(crear_user(name= "joshua", age=27, email="jos@gmail.com"))

def resumen_user(nombre, **kwargs):
    return nombre, kwargs

print(resumen_user("Ana", age=28, email="ana@mail.com"))
print(resumen_user("Luis", age=17))