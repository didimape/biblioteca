from datetime import datetime

class Recurso():
    def __init__(self, titulo, genero, duracion_prestamo = 3):
        self.titulo = titulo
        self.genero = genero
        self.disponible = True
        self.prestado_a = None
        self.duracion_prestamo = duracion_prestamo

    def __str__(self):
        if self.disponible == True:
            estado = "Disponible"
        else:
            estado = f"Prestado a {self.prestado_a.nombre}"
        return f"{self.titulo} ({self.genero}) - {estado} - Duración préstamo: {self.duracion_prestamo} días"
    
    def prestar(self, codigo):
        if not isinstance(codigo, Usuario):
            # return "Usuario no válido"
            raise ValueError("Usuario no válido")
        if self.disponible == True:

            usuario = codigo
            self.disponible = False
            self.prestado_a = usuario

            # Log
            """with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Prestado a {usuario.nombre} - {self.titulo} - {self.genero}\n")"""
            self.registrar_log(f"Prestado - {self.titulo} - {self.genero}")
            
            # Añadir a lista de préstamos
            # Añadimos el objeto en sí
            usuario.lista_prestamos.append(self)
        else:
            return f"{self.titulo} está prestado a {self.prestado_a.nombre}"
    
    def devolver(self):
        if self.prestado_a is not None:

            usuario = self.prestado_a

            """with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Devuelto por {usuario.nombre} - {self.titulo} - {self.genero}\n")"""   
            self.registrar_log(f"Devuelto - {self.titulo} - {self.genero}")
            
            usuario.lista_prestamos.remove(self)
            self.prestado_a = None
            self.disponible = True
        else:
            return f"{self.titulo} no está prestado a {self.prestado_a.nombre}"
        
    # LOG
    def registrar_log(self, mensaje):
        with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
            ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{ahora}] - {mensaje}\n")
    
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
        super().__init__(titulo, genero, duracion_prestamo = 3)
        self.num_paginas = num_paginas
    
    # Sobreescribir __str__
    def __str__(self):
        base = super().__str__()
        return f"{base} - {self.num_paginas} páginas"
    
class Revista(Recurso):
    def __init__(self, titulo, genero, numero_edicion):
        super().__init__(titulo, genero, duracion_prestamo = 7)
        self.numero_edicion = numero_edicion
    
    def __str__(self):
        base = super().__str__()
        return f"{base} - {self.numero_edicion} edición"
    
class DVD(Recurso):
    def __init__(self, titulo, genero, duracion_minutos):
        super().__init__(titulo, genero, duracion_prestamo = 2)
        self.duracion_minutos = duracion_minutos
    
    def __str__(self):
        base = super().__str__()
        return f"{base} - {self.duracion_minutos} minutos"
    

    
# Libros
l001 = Libro("El señor de los anillos", "Fantasía Medieval")
l002 = Libro("Harry Potter", "Fantasía Mágica")
l003 = Libro("Narnia", "Fantasía Aventuras")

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