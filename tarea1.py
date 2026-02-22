class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None

    
    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo

    
    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
            nuevo.anterior = actual

    
    def eliminar(self, dato):
        actual = self.cabeza

        while actual:
            if actual.dato == dato:
                
                if actual.anterior is None:
                    self.cabeza = actual.siguiente
                    if self.cabeza:
                        self.cabeza.anterior = None
                else:
                    actual.anterior.siguiente = actual.siguiente
                    if actual.siguiente:
                        actual.siguiente.anterior = actual.anterior
                return True
            actual = actual.siguiente

        return False


    def mostrar(self):
        if self.cabeza is None:
            print("La lista está vacía.")
            return

        actual = self.cabeza
        while actual:
            print(actual.dato, end=" <-> ")
            actual = actual.siguiente
        print("None")




def menu():
    lista = ListaDoble()

    while True:
        print("\nMENÚ ")
        print("1. Insertar al principio")
        print("2. Insertar al final")
        print("3. Eliminar por valor")
        print("4. Mostrar lista")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            dato = input("Ingrese el valor a insertar: ")
            lista.insertar_inicio(dato)
            print("Elemento insertado al inicio.")

        elif opcion == "2":
            dato = input("Ingrese el valor a insertar: ")
            lista.insertar_final(dato)
            print("Elemento insertado al final.")

        elif opcion == "3":
            dato = input("Ingrese el valor a eliminar: ")
            if lista.eliminar(dato):
                print("Elemento eliminado correctamente.")
            else:
                print("El valor no se encontró en la lista.")

        elif opcion == "4":
            print("Contenido de la lista:")
            lista.mostrar()

        elif opcion == "5":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

menu()