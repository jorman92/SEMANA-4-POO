"""
SISTEMA DE GESTIÓN DE BIBLIOTECA - Ejemplo POO
Caso del mundo real: Biblioteca universitaria con préstamos de libros
Conceptos: Clases, Herencia, Polimorfismo, Encapsulamiento, Composición
"""

from datetime import datetime

# CLASE LIBRO
class Libro:
    """Representa un libro en la biblioteca."""
    
    def __init__(self, isbn: str, titulo: str, autor: str):
        self._isbn = isbn
        self._titulo = titulo
        self._autor = autor
        self._disponible = True

    @property
    def titulo(self):
        return self._titulo

    @property
    def disponible(self):
        return self._disponible

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def __str__(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"[{self._isbn}] '{self._titulo}' por {self._autor} - {estado}"


# CLASE BASE USUARIO (para herencia)
class Usuario:
    """Clase base para usuarios de la biblioteca."""
    
    def __init__(self, id_usuario: str, nombre: str, email: str):
        self._id_usuario = id_usuario
        self._nombre = nombre
        self._email = email
        self._libros_prestados = []

    @property
    def nombre(self):
        return self._nombre

    def calcular_dias_prestamo(self) -> int:
        """Método base - será sobrescrito (polimorfismo)."""
        return 7

    def solicitar_prestamo(self, libro: Libro) -> bool:
        if libro.prestar():
            self._libros_prestados.append(libro)
            print(f"✓ Préstamo: '{libro.titulo}' para {self._nombre} ({self.calcular_dias_prestamo()} días)")
            return True
        print(f"✗ '{libro.titulo}' no disponible")
        return False

    def devolver_libro(self, libro: Libro):
        if libro in self._libros_prestados:
            libro.devolver()
            self._libros_prestados.remove(libro)
            print(f"✓ Devolución: '{libro.titulo}'")


# CLASE ESTUDIANTE (hereda de Usuario)
class Estudiante(Usuario):
    """Estudiante - hereda de Usuario."""
    
    def __init__(self, id_usuario: str, nombre: str, email: str, carrera: str):
        super().__init__(id_usuario, nombre, email)
        self._carrera = carrera

    def calcular_dias_prestamo(self) -> int:
        """Polimorfismo: estudiantes tienen 14 días."""
        return 14

    def __str__(self):
        return f"Estudiante: {self._nombre} - {self._carrera}"


# CLASE PROFESOR (hereda de Usuario)
class Profesor(Usuario):
    """Profesor - hereda de Usuario."""
    
    def __init__(self, id_usuario: str, nombre: str, email: str, departamento: str):
        super().__init__(id_usuario, nombre, email)
        self._departamento = departamento

    def calcular_dias_prestamo(self) -> int:
        """Polimorfismo: profesores tienen 30 días."""
        return 30

    def __str__(self):
        return f"Profesor: {self._nombre} - {self._departamento}"


# CLASE BIBLIOTECA (composición)
class Biblioteca:
    """Biblioteca que contiene libros y usuarios (composición)."""
    
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._catalogo = []
        self._usuarios = []

    def agregar_libro(self, libro: Libro):
        self._catalogo.append(libro)

    def registrar_usuario(self, usuario: Usuario):
        self._usuarios.append(usuario)

    def mostrar_disponibles(self):
        print(f"\n=== LIBROS EN {self._nombre.upper()} ===")
        for libro in self._catalogo:
            print(f"  • {libro}")


# FUNCIÓN PRINCIPAL
def main():
    print("\n" + "="*50)
    print("  SISTEMA DE BIBLIOTECA - POO EN PYTHON")
    print("="*50)

    # Crear biblioteca
    biblioteca = Biblioteca("Biblioteca Central")

    # Agregar libros
    libro1 = Libro("978-0-13-468599-1", "Clean Code", "Robert Martin")
    libro2 = Libro("978-84-204-8318-7", "Cien Años de Soledad", "García Márquez")
    libro3 = Libro("978-0-13-235088-4", "The Pragmatic Programmer", "David Thomas")
    
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # Registrar usuarios
    estudiante = Estudiante("E001", "María García", "maria@uni.edu", "Ingeniería")
    profesor = Profesor("P001", "Dr. Juan Pérez", "juan@uni.edu", "Computación")
    
    biblioteca.registrar_usuario(estudiante)
    biblioteca.registrar_usuario(profesor)

    # Mostrar catálogo
    biblioteca.mostrar_disponibles()

    # Realizar préstamos
    print("\n--- PRÉSTAMOS ---")
    estudiante.solicitar_prestamo(libro1)
    profesor.solicitar_prestamo(libro2)
    estudiante.solicitar_prestamo(libro2)  # Fallará

    # Demostrar polimorfismo
    print("\n--- POLIMORFISMO ---")
    print(f"{estudiante.nombre}: {estudiante.calcular_dias_prestamo()} días")
    print(f"{profesor.nombre}: {profesor.calcular_dias_prestamo()} días")

    # Devolver libro
    print("\n--- DEVOLUCIÓN ---")
    estudiante.devolver_libro(libro1)

    # Estado final
    biblioteca.mostrar_disponibles()

if __name__ == "__main__":
    main()