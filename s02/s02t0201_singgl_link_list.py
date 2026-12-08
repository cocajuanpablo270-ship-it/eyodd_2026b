# Creando la clase nodo
class Node:
    # Constructor
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def iter(self):
        current = self
        while current:
            value = current.data
            current = current.next
            yield value


if __name__ == "__main__":
    # Testear nuestra clase nodo
    node_01 = Node("eggs")
    node_02 = Node("hem")
    node_03 = Node("bacon")

    # Enlazando los nodos
    node_01.next = node_02
    node_02.next = node_03

    # List Traversal (Recorrido de la lista)
    for node_val in node_01.iter():
        print(node_val)