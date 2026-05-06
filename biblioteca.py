from datatime import datatime

class Database:
    def __init__(self, titulo, genero):
        self.titulo = titulo
        self.genero = genero
        self.prestado_a = None

class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.lista_prestamos = []

    

