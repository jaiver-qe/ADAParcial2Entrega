# ADA Parcial 2 — Soluciones de HackerRank (Binary Search Tree)

Este repositorio contiene las soluciones en Python para dos problemas de **HackerRank** enfocados en **Árboles Binarios de Búsqueda (BST)**, desarrollados para el segundo parcial de Análisis y Diseño de Algoritmos (ADA).

## Estructura del proyecto

```text
ADA Parcial 2/
├── Ejercicio 1/
│   └── BST-LowestCommonAncestor.py
├── Ejercicio 2/
│   └── BST-Insertion.py
└── README.md
```

---

## Ejercicios

### 1. Binary Search Tree: Lowest Common Ancestor
- **Archivo:** [`Ejercicio 1/BST-LowestCommonAncestor.py`](Ejercicio%201/BST-LowestCommonAncestor.py)
- **Descripción:** Dado un árbol binario de búsqueda y dos valores `v1` y `v2`, encuentra su **ancestro común más bajo (LCA)**.
- **Enfoque (`lca(root, v1, v2)`):**
  - Implementación **iterativa** que aprovecha la propiedad del BST:
    - Si `v1` y `v2` son menores que el nodo actual, el ancestro está en el subárbol izquierdo (`actual.left`).
    - Si ambos son mayores, el ancestro está en el subárbol derecho (`actual.right`).
    - En caso contrario (uno está a la izquierda y el otro a la derecha, o uno coincide con el nodo actual), el nodo actual es el LCA.
- **Complejidad:**
  - **Tiempo:** `O(h)` donde `h` es la altura del árbol (`O(log n)` si está balanceado, `O(n)` en el peor caso si está degenerado).
  - **Espacio:** `O(1)`, al ser iterativo y usar memoria auxiliar constante.
- **Entrada esperada (STDIN):**
  1. Un entero `t` (cantidad de nodos).
  2. `t` enteros separados por espacio para construir el BST.
  3. Dos enteros `v1` y `v2` separados por espacio.
- **Salida (STDOUT):** El valor (`info`) del nodo ancestro común más bajo.

**Ejemplo:**
```text
Entrada:
6
4 2 3 1 7 6
1 7

Salida:
4
```

---

### 2. Binary Search Tree: Insertion
- **Archivo:** [`Ejercicio 2/BST-Insertion.py`](Ejercicio%202/BST-Insertion.py)
- **Descripción:** Implementa la inserción de nodos en un árbol binario de búsqueda manteniendo el invariante de orden del BST y luego imprime el recorrido en preorden (`preOrder`).
- **Enfoque (`BinarySearchTree.insert(val)`):**
  - Implementación **recursiva** mediante la función auxiliar `_insertar(nodo, val)`:
    - Caso base: si `nodo` es `None`, crea y retorna un nuevo `Node(val)`.
    - Si `val < nodo.info`, inserta en `nodo.left`; de lo contrario, inserta en `nodo.right`.
  - Al finalizar las inserciones, ejecuta `preOrder(tree.root)` imprimiendo los valores separados por espacio.
- **Complejidad:**
  - **Tiempo:** `O(h)` donde `h` es la altura del árbol (`O(log n)` si está balanceado, `O(n)` en el peor caso si está degenerado).
  - **Espacio:** `O(h)` debido a la pila de llamadas de la recursión.
- **Entrada esperada (STDIN):**
  1. Un entero `t` (cantidad de nodos a insertar).
  2. `t` enteros separados por espacio.
- **Salida (STDOUT):** Los valores del árbol en recorrido **preorden** separados por espacio.

**Ejemplo:**
```text
Entrada:
6
4 2 3 1 7 6

Salida:
4 2 1 3 7 6
```

---

## Requisitos y ejecución

- **Requisitos:** Python 3.x (no requiere librerías externas).

Para ejecutar cualquiera de los scripts desde la raíz del proyecto, pásales la entrada estándar por consola:

```powershell
python "Ejercicio 1/BST-LowestCommonAncestor.py"
```

```powershell
python "Ejercicio 2/BST-Insertion.py"
```
