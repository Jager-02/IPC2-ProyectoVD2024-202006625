# IPC2_Tarea1VD_-202006625
Sistema de gestión para una biblioteca digital

## Descripción
Este proyecto es un sistema de gestión para una biblioteca digital desarrollado en Python. Utiliza principios de **Programación Orientada a Objetos (POO)**, como herencia, encapsulamiento y polimorfismo. Permite gestionar libros, revistas y videos, proporcionando funcionalidades como agregar, buscar, prestar y devolver recursos.

---

## Funcionalidades
El sistema incluye las siguientes funcionalidades:
1. **Ingresar Recurso**: Permite agregar libros, revistas o videos a la biblioteca.
2. **Buscar Recurso**:
   - Por autor.
   - Por tipo de recurso (Libro, Revista, Video).
3. **Listar Recursos Disponibles**: Muestra todos los recursos que están disponibles para ser prestados.
4. **Eliminar Recurso**: Permite eliminar recursos por su nombre.
5. **Prestar Recurso**: Cambia la disponibilidad del recurso a `No disponible`.
6. **Devolver Recurso**: Cambia la disponibilidad del recurso a `Disponible`.
7. **Salir**: Termina la ejecución del programa.

---

## Requisitos
Python 3.8 o superior.
Editor de texto o IDE como VS Code, PyCharm, etc.

## Estructura del Proyecto
```plaintext
project/
│
├── biblioteca/
│   ├── recurso.py       # Clase base Recurso
│   ├── libro.py         # Clase derivada Libro
│   ├── revista.py       # Clase derivada Revista
│   ├── video.py         # Clase derivada Video
│   ├── biblioteca.py    # Clase para gestionar los recursos
│
└── main.py              # Archivo principal con el menú interactivo

