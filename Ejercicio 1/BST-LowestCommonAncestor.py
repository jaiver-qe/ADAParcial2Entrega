class Node:
    def __init__(self, info): 
        self.info = info  
        self.left = None  
        self.right = None 
        self.level = None 

    def __str__(self):
        return str(self.info) 

class BinarySearchTree:
    def __init__(self): 
        self.root = None

    def create(self, val):  
        if self.root == None:
            self.root = Node(val)
        else:
            current = self.root
         
            while True:
                if val < current.info:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                elif val > current.info:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                else:
                    break

# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
class Node:
      def __init__(self,info): 
          self.info = info  
          self.left = None  
          self.right = None 
           

       // this is a node of the tree , which contains info as data, left , right
'''

def lca(root, v1, v2):
  actual = root 
  while actual: 

      if v1 < actual.info and v2 < actual.info:
          actual = actual.left
      elif v1 > actual.info and v2 > actual.info:
          actual = actual.right
      else:
          return actual

# Complejidad: Debido a que el algoritmo baja por un solo
# camino desde la raiz hacia abajo, descartando un subarbol completo en cada
# paso. El tiempo es proporcional a la altura del arbol, O(h) y
# O(log n) si esta balanceado, en el peor caso seria O(n) si esta degenerado.
# En cuanto al espacio en memoria al ser un algoritmo iteractivo solo usa una variable
# entonces seria O(1) .     

tree = BinarySearchTree()
t = int(input())

arr = list(map(int, input().split()))

for i in range(t):
    tree.create(arr[i])

v = list(map(int, input().split()))

ans = lca(tree.root, v[0], v[1])
print (ans.info)
