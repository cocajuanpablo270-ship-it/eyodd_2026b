# Importar el elemento Nodo
from s02t0201_singgl_link_list import Node


# Empezar la definición de Stack
class Stack:
    # Constructor
    def __init__(self):
        self.top = None  # Top apunta al nodo de la cima
        self.size = 0    # size guarda valores numéricos

    # Verifica si está vacía
    # Si el stack está vacío debe retornar verdadero
    def is_empty(self):
        return self.top is None

    # Método push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Método pop (alineado a 4 espacios, fuera de push)
    def pop(self):
        if self.is_empty():
            return None
        # Tomo la referencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Operación peek (alineado a 4 espacios)
    # Permite inspeccionar el elemento del top sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de la pila (alineado a 4 espacios)
    def clear(self):
        self.top = None
        self.size = 0

    # Retornar el tamaño de la pila (alineado a 4 espacios)
    def get_size(self):
        return self.size

    # Imprime el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)


# Crear una función principal
def main():
    # Creo el stack
    book_stack = Stack()

    # Agregar
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño cerdo capitalista")
    book_stack.push("MoneyCoach")
    book_stack.push("Padre rico, Padre pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")

    while not book_stack.is_empty():
        print(book_stack.pop())


if __name__ == "__main__":
    main()