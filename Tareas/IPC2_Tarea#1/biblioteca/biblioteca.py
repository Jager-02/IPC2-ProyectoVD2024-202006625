class Biblioteca:
    def __init__(self):
        self.recursos = []

    def agregar_recurso(self, recurso):
        self.recursos.append(recurso)
        print(f"Recurso {recurso.nombre} agregado correctamente")

    def buscar_recurso_por_autor(self, autor):
        resultados = [r for r in self.recursos if r.autor.lower() == autor.lower()]
        return resultados
    
    def buscar_recurso_por_tipo(self, tipo):
        resultados = [r for r in self.recursos if r.__class__.__name__.lower() == tipo.lower()]
        return resultados
    
    def listar_recursos_disponibles(self):
        disponibles = [r for r in self.recursos if r.disponibilidad]
        return disponibles
    
    def eliminar_recurso(self, nombre):
        for recurso in self.recursos:
            if recurso.nombre.lower() == nombre.lower():
                self.recursos.remove(recurso)
                print(f"Recurso {recurso.nombre} eliminado correctamente")
                return
        print(f"Recurso {nombre} no encontrado")

    def prestar_recurso(self, nombre):
        for recurso in self.recursos:
            if recurso.nombre.lower() == nombre.lower():
                if recurso.disponibilidad:
                    recurso.disponibilidad = False
                    print(f"Recurso {recurso.nombre} prestado correctamente")
                    return
                else:
                    print(f"Recurso {recurso.nombre} no disponible")
                    return
        print(f"Recurso {nombre} no encontrado")

    def devolver_recurso(self, nombre):
        for recurso in self.recursos:
            if recurso.nombre.lower() == nombre.lower():
                if not recurso.disponibilidad:
                    recurso.disponibilidad = True
                    print(f"Recurso {recurso.nombre} devuelto correctamente")
                else:
                    print(f"Recurso {recurso.nombre} ya disponible")
                return
        print(f"Recurso {nombre} no encontrado")