from datetime import datetime

class Recurso():
    def __init__(self, titulo, genero):
        self.titulo = titulo
        self.genero = genero
        self.prestado_a = None

    def __str__(self):
        if self.prestado_a is None:
            estado = "Disponible"
        else:
            estado = f"Prestado a {self.prestado_a.nombre}"
        return f"{self.titulo} ({self.genero}) - {estado}"
    
    def prestar(self, codigo):
        if not isinstance(codigo, Usuario):
            return "Usuario no válido"
        if self.prestado_a is None:
            self.prestado_a = codigo
            # Log
            with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Prestado a {self.prestado_a.nombre} - {self.titulo} - {self.genero}\n")
            # Añadir a lista de préstamos
            # Añadimos el objeto en sí
            codigo.lista_prestamos.append(self)
        else:
            return f"{self.titulo} está prestado a {self.prestado_a.nombre}"
    
    def devolver(self, codigo):
        
        if self.prestado_a == codigo:
            
            with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Devuelto por {codigo.nombre} - {self.titulo} - {self.genero}\n")   
            codigo.lista_prestamos.remove(self)
            self.prestado_a = None
        else:
            return f"{self.titulo} no está prestado a {codigo.nombre}"
    
class Usuario():
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.lista_prestamos = []
        
    def mostrar_prestamos(self):
        for recurso in self.lista_prestamos:
            print(recurso)
# Herencias (Subclase)
class Libro(Recurso):
    def __init__(self, titulo, genero, num_paginas):
        super().__init__(titulo, genero)
        self.num_paginas = num_paginas
    
    # Sobreescribir __str__
    def __str__(self):
        base = super().__str__()
        return f"{base} - {self.num_paginas} páginas"
    
    
# Libros
l001 = Recurso("El señor de los anillos", "Fantasía Medieval")
l002 = Recurso("Harry Potter", "Fantasía Mágica")
l003 = Recurso("Narnia", "Fantasía Aventuras")

# Usuarios
p001 = Usuario("Ana García", "001")
p002 = Usuario("Juan Gómez", "002")
p003 = Usuario("Begoña Alonso", "003")

# Préstamo
l001.prestar(p001)
l002.prestar(p001)

print(l001)
print(p001.lista_prestamos)

l001.devolver(p001)

print(p001.lista_prestamos)
p001.mostrar_prestamos()

# Uso subclase
l001 = Libro("El señor de los anillos", "Fantasía", 1200)
print(l001)