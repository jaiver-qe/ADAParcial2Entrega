class Node:
    def __init__(self, info):
        self.info = info  
        self.left = None  
        self.right = None 
        self.level = None 

    def __str__(self):
        return str(self.info) 

def preOrder(root):
    if root == None:
        return
    print (root.info, end=" ")
    preOrder(root.left)
    preOrder(root.right)
    
class BinarySearchTree:
    def __init__(self): 
        self.root = None

#Node is defined as
#self.left (the left child of the node)
#self.right (the right child of the node)
#self.info (the value of the node)

    def insert(self, val):
        
        def _insertar(nodo, val):
            
            if nodo is None:
                return Node(val)
            if val < nodo.info:
                nodo.left = _insertar(nodo.left, val) 
            else:
                nodo.right = _insertar(nodo.right, val)
            return nodo

        # aqui debemos arrancar la recursion desde la raiz
        self.root = _insertar(self.root, val)

        # Complejidad: Este algoritmo tendria complejidad O(h), porque dependeria de la altura del arbol
        # hacemos una llamada por nivel y cada una hace un trabajo constante.
        # Para un arbol balanceado seria O (Log n) y para un arbol degenerado seria O(n)
        # y el espacio en memoria tambien pasaria a deoender de la altura asi que seria O(h)

tree = BinarySearchTree()
t = int(input())

arr = list(map(int, input().split()))

for i in range(t):
    tree.insert(arr[i])

preOrder(tree.root)
