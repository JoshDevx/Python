from typing import Protocol

class SolicitanteProtocol(Protocol):
    def solicitar_libro(self, titulo: str) -> str:
        """Metodo que debe implementar cualquier solicitante"""
        ...


class LibroProtocol(Protocol):
    def prestar_libro(self,titulo):
        """ Metodo que permite prestar libro"""
        ...
    
    def duracion_prestamo(self, duracion):
        """Metodo que permite saber la duracion de prestamo de un libro"""
        ...
class Usuario:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula
        self.libros_prestados = []

    def solicitar_libro(self):
        return "Libro prestado exitosamente"


class Estudiante(Usuario):
    def __init__(self, nombre, cedula, carrera):
        super().__init__(nombre, cedula)
        self.carrera = carrera
        self.limite_libros = 3

    def solicitar_libro(self, titulo):
        if len(self.libros_prestados) < self.limite_libros:
            self.libros_prestados.append(titulo)
            return f"Prestamo del libro: {titulo} autorizado"
        else:
            return f"Prestamo denegado, limite {self.limite_libros} de libros alcanzado"

    def devolver_libro(self, titulo):
        if titulo in self.libros_prestados:
            self.libros_prestados.remove(titulo)
            return f"El libro: {titulo}, fue devuelto"
        else:
            return f"El libro: {titulo}, no se encuentra en la lista de prestados"


class Profesor(Usuario):
    def __init__(self, nombre, cedula):
        super().__init__(nombre, cedula)
        self.limite_libros = None

    def solicitar_libro(self, titulo):
        self.libros_prestados.append(titulo)
        return f"Prestamo del libro {titulo} autorizado"


class Libro:
    def __init__(self, titulo, autor, isbn, disponible):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible
    
    def __str__(self):
        return f"{self.titulo} - {self.autor} - {self.isbn} - {self.disponible}"
    
        
    def prestar_libro(self):
        return "Libro prestado"

    
    def duracion_prestamo(self):
        return "Duracion de prestamo"


class Libro_fisico(Libro):
    def __init__(self, titulo, autor, isbn, disponible):
        super().__init__(titulo, autor, isbn, disponible)

    
    def prestar_libro(self):
        return "Libro prestado"
    
    def duracion_prestamo(self):
        return "14 días"


class Libro_digital(Libro):
    def __init__(self, titulo, autor, isbn, disponible):
        super().__init__(titulo, autor, isbn, disponible)

    
    def prestar_libro(self):
        return "Libro prestado"
    
    def duracion_prestamo(self):
        return "10 días"

mi_libro = Libro_fisico(
    "Juego de Tronos",
    "Jayden Mendoza",
    "12345",
    True
)

otro_libro_disponible = Libro_digital(
    "Puerkis",
    "Janelly Ruiz",
    "1547",
    True
)

otro_libro = Libro_digital(
    "Puerkis",
    "Janelly Ruiz",
    "1547",
    False
)

class Biblioteca:
    def __init__(self, name) -> None:
        self.name = name
        self.libros = []
        self.usuarios = []

    def libros_disponibles(self):
        return [
            libro.titulo
            for libro in self.libros
            if libro.disponible
        ]
    
    
biblioteca = Biblioteca("Platzi Biblioteca")
biblioteca.libros = [mi_libro, otro_libro, otro_libro_disponible]

print(biblioteca.libros_disponibles())