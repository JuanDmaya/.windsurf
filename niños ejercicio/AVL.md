
ÁRBOL BINARIO BALANCEADO (AVL o ABL)

Un Árbol Binario de Búsqueda Balanceado, también conocido como Árbol AVL o Árbol Binario Balanceado (ABL), es una versión mejorada del Árbol Binario de Búsqueda (ABB) que tiene como objetivo mantener el árbol equilibrado para garantizar que las operaciones de búsqueda, inserción y eliminación se realicen de manera eficiente.

En un ABB normal, si los datos se insertan en orden ascendente o descendente, el árbol puede volverse muy “inclinado” hacia un lado, pareciéndose más a una lista. Esto provoca que las búsquedas sean más lentas.
El Árbol AVL evita este problema equilibrando automáticamente su estructura cada vez que se agrega o elimina un nodo.

FUNCIONAMIENTO DEL ÁRBOL AVL

Cada nodo del árbol almacena, además de su valor o clave (por ejemplo, el ID del niño), un factor de equilibrio, que se calcula como:

Factor de equilibrio = Altura del subárbol izquierdo – Altura del subárbol derecho.

Este valor solo puede ser -1, 0 o 1 para que el árbol esté balanceado.

Si el factor de equilibrio es 0, el nodo está perfectamente equilibrado.

Si es 1, significa que el subárbol izquierdo es un nivel más alto.

Si es -1, significa que el subárbol derecho es un nivel más alto.

Si el valor es mayor que 1 o menor que -1, el árbol está desequilibrado y debe ajustarse mediante rotaciones.

ROTACIONES EN EL ÁRBOL AVL

Las rotaciones son movimientos que reestructuran el árbol para restaurar el equilibrio.
Existen cuatro tipos de rotaciones:

Rotación simple a la derecha:
Se usa cuando el desequilibrio está en el subárbol izquierdo del hijo izquierdo.
El nodo que está más a la izquierda sube, y el nodo desequilibrado baja a la derecha.

Rotación simple a la izquierda:
Se usa cuando el desequilibrio está en el subárbol derecho del hijo derecho.
El nodo que está más a la derecha sube, y el nodo desequilibrado baja a la izquierda.

Rotación doble a la derecha (izquierda-derecha):
Se usa cuando el desequilibrio está en el subárbol derecho del hijo izquierdo.
Primero se hace una rotación simple a la izquierda en el hijo, y luego una rotación simple a la derecha en el nodo principal.

Rotación doble a la izquierda (derecha-izquierda):
Se usa cuando el desequilibrio está en el subárbol izquierdo del hijo derecho.
Primero se hace una rotación simple a la derecha en el hijo, y luego una rotación simple a la izquierda en el nodo principal.

Con estas rotaciones, el árbol se mantiene siempre balanceado, lo que asegura que las búsquedas y las inserciones sigan siendo rápidas, incluso con muchos datos.

EJEMPLO CON NIÑOS

Igual que antes, representaremos cada nodo con un niño que tiene un ID único, un nombre y una edad.
El ID se utiliza como la clave que determina la posición en el árbol.
Si el árbol se desequilibra, se aplicarán las rotaciones correspondientes.

PASO A PASO

Insertamos al primer niño, que será la raíz:
Niño: ID = 30, Nombre: Lucas, Edad: 7
Lucas es la raíz del árbol.

Insertamos otro niño:
Niño: ID = 20, Nombre: Sofía, Edad: 5
Como 20 < 30, Sofía se coloca a la izquierda de Lucas.

Insertamos otro niño:
Niño: ID = 10, Nombre: Valentina, Edad: 6
Se compara con 30 → 10 < 30 → va a la izquierda (Sofía).
Luego con 20 → 10 < 20 → se coloca a la izquierda de Sofía.

Hasta este punto, el árbol está desequilibrado porque el subárbol izquierdo tiene más niveles que el derecho.
El factor de equilibrio de la raíz (Lucas) es 2, lo que indica un desequilibrio hacia la izquierda.

Para equilibrarlo, se aplica una rotación simple a la derecha sobre Lucas.

Antes de la rotación:

        [30 - Lucas]
        /
  [20 - Sofía]
  /


[10 - Valentina]

Después de la rotación:

        [20 - Sofía]
       /             \


[10 - Valentina] [30 - Lucas]

Ahora el árbol vuelve a estar balanceado.

Si insertamos otro niño:

Niño: ID = 40, Nombre: Mateo, Edad: 8
Se compara con 20 → 40 > 20 → va a la derecha (Lucas).
Se compara con 30 → 40 > 30 → se coloca a la derecha de Lucas.
El árbol sigue balanceado, ya que la diferencia de alturas entre los subárboles sigue siendo menor o igual a 1.

Estructura final:

        [20 - Sofía]
       /             \


[10 - Valentina] [30 - Lucas]

[40 - Mateo]

CASO DE ID REPETIDO

Si intentamos agregar otro niño con un ID que ya existe, por ejemplo:
Niño: ID = 30, Nombre: Andrés, Edad: 9
El árbol no permitirá la inserción, porque el ID debe ser único.
Cada niño representa un nodo con una clave distinta, y si se repite el ID se rompe la regla de unicidad del árbol.

https://medium.com/@Mellamoluis16/estructuras-de-datos-listas-doblemente-enlazadas-y-%C3%A1rboles-binarios-e3ff07e0a726 puedes apoyarte de este enlace para entender mejor el concepto de AVL.