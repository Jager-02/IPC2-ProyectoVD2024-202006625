from biblioteca.libro import Libro
from biblioteca.revista import Revista
from biblioteca.video import Video
from biblioteca.biblioteca import Biblioteca
from menus import *
# Crear instancia de Biblioteca
mi_biblioteca = Biblioteca()

def menu_principal():
    while True:
        menuPrincipal()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ingresar_recurso()
        elif opcion == "2":
            buscar_recurso()
        elif opcion == "3":
            eliminar_recurso()
        elif opcion == "4":
            listar_recursos()
        elif opcion == "5":
            prestar_recurso()
        elif opcion == "6":
            devolver_recurso()
        elif opcion == "7":
            print("¡Gracias por usar el sistema de biblioteca!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

def ingresar_recurso():
    while True:
        ingresarRecurso()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del libro: ")
            autor = input("Autor: ")
            año = int(input("Año: "))
            genero = input("Género: ")
            paginas = int(input("Número de páginas: "))
            mi_biblioteca.agregar_recurso(Libro(nombre, autor, año, genero, paginas))
        elif opcion == "2":
            nombre = input("Nombre de la revista: ")
            autor = input("Autor: ")
            año = int(input("Año: "))
            frecuencia = input("Frecuencia de publicación (Semanal, Mensual, Anual): ")
            mi_biblioteca.agregar_recurso(Revista(nombre, autor, año, frecuencia))
        elif opcion == "3":
            nombre = input("Nombre del video: ")
            autor = input("Autor: ")
            año = int(input("Año: "))
            duracion = int(input("Duración (minutos): "))
            formato = input("Formato (DVD/Bluray/Digital): ")
            mi_biblioteca.agregar_recurso(Video(nombre, autor, año, duracion, formato))
        elif opcion == "4":
            break
        else:
            print("Opción inválida. Intente de nuevo.")

def buscar_recurso():
    while True:
        buscarRecurso()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            autor = input("Ingrese el autor: ")
            resultados = mi_biblioteca.buscar_recurso_por_autor(autor)
            if resultados:
                for recurso in resultados:
                    print(recurso)
            else:
                print("No se encontraron recursos para el autor proporcionado.")
        elif opcion == "2":
            tipo = input("Ingrese el tipo (Libro/Revista/Video): ")
            resultados = mi_biblioteca.buscar_recurso_por_tipo(tipo)
            if resultados:
                for recurso in resultados:
                    print(recurso)
            else:
                print("No se encontraron recursos del tipo proporcionado.")
        elif opcion == "3":
            break
        else:
            print("Opción inválida. Intente de nuevo.")

def eliminar_recurso():
    nombre = input("\nIngrese el nombre del recurso a eliminar: ")
    mi_biblioteca.eliminar_recurso(nombre)

def listar_recursos():
    print("\n--- Recursos Disponibles ---")
    for recurso in mi_biblioteca.listar_recursos_disponibles():
        print(recurso)

def prestar_recurso():
    nombre = input("\nIngrese el nombre del recurso a prestar: ")
    mi_biblioteca.prestar_recurso(nombre)

def devolver_recurso():
    nombre = input("\nIngrese el nombre del recurso a devolver: ")
    mi_biblioteca.devolver_recurso(nombre)

# Iniciar el programa
if __name__ == "__main__":
    menu_principal()
