class Usuario():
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

    def devolver_libro(self):
        if len(self.libros_prestados) > 0:
            return f""




class Profesor(Usuario):
    def __init__(self, nombre, cedula):
        super().__init__(nombre, cedula)
        self.limite_libros = None

    def solicitar_libro(self, titulo):
        self.libros_prestados.append(titulo)
        return f"Prestamo del libro {titulo} autorizado"


estudiante = Estudiante("Jayden", "123456", "Sistemas")
profesor = Profesor("Meredyth", "14567")

print(estudiante.solicitar_libro("Python basico"))
print(estudiante.solicitar_libro("Python Intermedio"))
print(estudiante.solicitar_libro("Python Avanzado"))
print(estudiante.solicitar_libro("Python FastAPI"))

print(profesor.solicitar_libro("Python basico"))
print(profesor.solicitar_libro("Python Intermedio"))
print(profesor.solicitar_libro("Python Avanzado"))
print(profesor.solicitar_libro("Python FastAPI"))