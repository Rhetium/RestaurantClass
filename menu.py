import comidas

class menu:
    def __init__(self, nombre):
        self.nombre = nombre
        self.platos = []
    
    def mostrar_menu(self):
        print(f"Menú: {self.nombre}")
        for plato in self.platos:
            print(f"- {plato.nombre} : ${plato.precio:.2f}")

    def agregar_plato(self, nombre_plato):
        plato = comidas.comida(nombre_plato)
        self.platos.append(plato)

    def eliminar_plato(self, nombre_plato):
        for plato in self.platos:
            if plato.nombre == nombre_plato:
                self.platos.remove(plato)
                return True
            
    def ingresarPrecioPlato(self,nombre, precio):
        for plato in self.platos:
            if plato.nombre == nombre:
                plato.establecer_precio(precio)
                return True
            
    def ingresarIngredientePlato(self, nombre_plato, nombre_ingrediente, cantidad, unidad):
        for plato in self.platos:
            if plato.nombre == nombre_plato:
                plato.agregar_ingrediente(nombre_ingrediente, cantidad, unidad)
                return True