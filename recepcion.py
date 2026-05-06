from datetime import datetime


class Database:
    def __init__(self, titulo, genero):
        # Características
        self.titulo = titulo
        self.genero = genero
        self.prestado_a = None # None = disponible
        

    def __str__(self):
        if self.prestado_a is None:
            estado = "Disponible"
        else:
            estado = f"Prestado a {self.prestado_a}"
        return f"{self.titulo} ({self.genero}) - {estado}"

    def prestar(self, nombre_usuario):
        if self.prestado_a is None:
            self.prestado_a = nombre_usuario
            with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Prestado a {self.prestado_a} - {self.titulo} - {self.genero}\n")
            self.lista_prestamos += self.titulo
        else:
            return f"{self.titulo} está prestado a {self.prestado_a}"
        
    def devolver(self, prestado_a):
        
        if self.prestado_a is not None:
            
            with open("biblioteca_log.txt", "a", encoding="utf-8") as f:
                ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{ahora}] - Devuelto por {self.prestado_a} - {self.titulo} - {self.genero}\n")   
            self.lista_prestamos -= self.titulo
            self.prestado_a = None
        else:
            return f"{self.titulo} no está prestado a nadie"
        
    biblioteca = {}
    """ def nuevo_libro(titulo, genero):
        biblioteca[titulo] = genero

    nuevo_libro("El Hobbit", "Fantasía") """

class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.lista_prestamos = []
    
    def mostrar_prestamos(prestamos_activos):
        for libro in prestamos_activos:
            print(libro)

r = Database("El Hobbit", "Fantasía")
n = Database("Narnia", "Fantasía")
hp = Database("Harry Potter", "Fantasía")

ag = Usuario("Ana Garcia", "001")
jc = Usuario("Juan Carlos", "002")
cl = Usuario("Carlos López", "003")

print (r)
r.prestar(ag.nombre)
n.prestar(ag.nombre)
print (r)
ag.mostrar_prestamos(r.lista_prestamos)
r.prestar("Carlos López")
print(r)
r.devolver("Ana Garcia")
print(r)

        
    

    

        