import ingredientes

class comida:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ingredientes = []
        self.precio = 0.0

    def agregar_ingrediente(self, nombre, cantidad, unidad):
        ingrediente = ingredientes.ingredente(nombre, cantidad, unidad)
        self.ingredientes.append(ingrediente)
    
    def establecer_precio(self, precio):
        self.precio = precio

    