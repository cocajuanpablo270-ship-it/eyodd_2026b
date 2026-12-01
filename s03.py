# Importando clase node 
from s02t0201_singgl_link_list import Node

# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Consturctor de la clase de una lista enlazada
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0


    # Busqueda de datos en la lista
    def search(self, data):
        for value in self.head.iter():
            if value.lower() == data.lower():
                return value
        return None

    # Metodo de insercion de Nodo en la lista
    def append(self, data):
        # Creo el nodo
        new_node = Node(data)

        # Si hay un Tail, el nuevo nodo
        # Pasa a ser el nuevo Tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        # Si no hay Tail
        else:
            self.tail = new_node
            self.head = new_node
        # Se incrementa size en 1
        self.size += 1
    
    # Insertando en posicion intermedia
    # [A-->B-->C] 0 4
    # [1 2 3]
    # [size = 3]  
    def append_at_location(self, data, index):
        if index < 0 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rangox")

        # Crear un nuevo nodo
        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node

            # Incrementando en 1 el tamaño
            self.size +=1

        # Crdeando variables de control
        # para las inserciones intermedias
        current = self.head
        prev = None
        position = 1

        # Tranversal (Recorrido)
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1
        # Llegando a la posicion 
        # Estoy al final?
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return
        # Si llegamos a una posicion in termedi
        new_node.next = current
        prev.next = new_node
        self.size += 1

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next



# 1 Creo funcion principal 
def main():
    # Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()
    # Agregar elementos a la lista 
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    # Imprimiendo la lista
    my_list.print_list()

    print("\n--- Insertando dato intermedio ---")
    
    my_list.append_at_location("salt", 2)

    my_list.print_list()

    # Probando la funcion de busqueda
    data_to_search = ["salt", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value:
            print(f"✔️  Se encontro en la lista: {found_value}")
        else:
            print(f"❌ Elemento no encontrado: {data}")

# evaluo el valor de __name__
if __name__ == "__main__":
    main()