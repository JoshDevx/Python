class Libro():
    def __init__(self, titulo, autor, isbn,disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible
        self.__numero_de_prestamos = 0 # Atributo privado
    
    def __str__(self):
        return f"{self.titulo} por {self.autor}, disponible: {self.disponible}"
    
    def cambiar_disponibilidad(self):
        if self.disponible:
            self.disponible = False
        else:
            self.disponible = True
    
    def verificar_disponibilidad(self):
        if self.disponible:
            print("Libro Disponible ")
        else:
            print("Libro no Disponible")

    def prestrar_libro(self):
        if self.disponible:
            self.__numero_de_prestamos += 1
            self.cambiar_disponibilidad()
            print("Prestado exitosamente")
        else:
            print("El Libro no se encuentra disponible")

    def devolver_libro(self):
        if self.disponible:
            print("Denegado - El libro se encuentra disponible")
        else:
            self.cambiar_disponibilidad()
            print("Libro devuelto correctamente")
    
    def es_popular(self):
        return self.__numero_de_prestamos >= 5
    
    #Metodos de acceso
    
    def get_numero_de_prestamos(self):
        return self.__numero_de_prestamos
    
    def set_numero_de_prestamos(self, valor):
        self.__numero_de_prestamos = valor
    

mi_libro = Libro("100 Años de soledad", "Gabriel Garcia Marquez", "145", True)
otro_libro = Libro("el principitp", "Saint", "4568", False)

mi_libro.cambiar_disponibilidad()
otro_libro.cambiar_disponibilidad()

catalago = [mi_libro, otro_libro]

for libro in catalago:
    print(libro)

mi_libro.set_numero_de_prestamos(10)

mi_libro.verificar_disponibilidad()
mi_libro.prestrar_libro()


print(mi_libro.get_numero_de_prestamos())

print(mi_libro.es_popular())