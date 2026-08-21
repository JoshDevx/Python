"""
class User: → defines el molde
__init__ → el "constructor", se ejecuta automáticamente al crear un objeto nuevo. Es donde defines qué datos necesita cada usuario.
self → representa "este objeto en particular". Cada atributo que le asignas con self.algo = ... queda pegado a esa instancia específica.
"""

class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email


#Para crear un objeto (una "instancia" de la clase):
ana = User("Ana", 28, "ana@mail.com")
print(ana.name)   # Ana
print(ana.age)    # 28


"""
Métodos: funciones que viven dentro de la clase
Antes tenías funciones sueltas que operaban sobre un dict. 
Ahora esas funciones viven dentro del objeto:
"""
class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def es_mayor_de_edad(self):
        return self.age >= 18

    def mostrar_info(self):
        print(f"{self.name} - {self.age} años - {self.email}")


"""
@classmethod
Un método normal opera sobre una instancia ya creada (self). 
Un @classmethod opera sobre la clase misma, y su primer parámetro es cls 
(la clase) en vez de self. 
El uso más común: constructores alternativos — otras formas de crear el objeto además del __init__ normal.
"""
class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], int(data["age"]), data["email"])


datos = {"name": "Luis", "age": "17", "email": "luis@mail.com"}
luis = User.from_dict(datos)   # se llama sobre la CLASE, no sobre un objeto
print(luis.age)  # 17 (ya convertido a int)


"""
@staticmethod
Es una función que vive dentro de la clase (por organización, 
porque está relacionada temáticamente), 
pero no necesita ni self ni cls — no le importa el objeto ni la clase, 
solo hace su trabajo con lo que le pasas.
"""

class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    @staticmethod
    def email_valido(email):
        return "@" in email and "." in email


print(User.email_valido("ana@mail.com"))   # True
print(User.email_valido("ana-mail"))       # False