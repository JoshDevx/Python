"""
Paradigma de la programacion que parte del concepto de "Objetos" como base
Contienen informacion en forma de campo(atributos o propiedades)
Capaces de interactuar y modificar los valores contenidos en sus campos
o atributos(estados) a traves de sus metodos(comportamientos)
"""
"""
Clase: plantilla en la que se definen los atributos y metodos,
predeterminados de un tipo de objeto.

'class ClassName:
    pass
'

Objeto: Instancia de una clase

'
new_obj = ClassName()
'
"""

#Creacion de una clase
class Dog:
    #constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    #Metodo
    def mostrar_info(self):
        print(f"{self.name} - {self.age}")

#Instanciar una clase
dog_1 = Dog("Dracko", 5)

dog_1.mostrar_info()