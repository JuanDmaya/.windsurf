# Reglas de Python - Programación Orientada a Objetos
## Patrón Model-Controller-Service

---

## 📚 Estructura del Proyecto

```
proyecto/
│
├── models/          # Clases que representan datos
│   ├── __init__.py
│   └── usuario.py
│
├── services/        # Lógica de negocio
│   ├── __init__.py
│   └── usuario_service.py
│
├── controllers/     # Manejo de peticiones/interacciones
│   ├── __init__.py
│   └── usuario_controller.py
│
└── main.py         # Punto de entrada
```

---

## 🎯 1. MODELS (Modelos)

### ¿Qué son?
Los **modelos** representan los datos de tu aplicación. Son clases simples que definen la estructura de tus objetos.

### Reglas:
- ✅ Solo contienen **atributos** y **métodos básicos** (getters, setters, validaciones simples)
- ✅ NO contienen lógica de negocio compleja
- ✅ Usan `__init__` para inicializar atributos
- ✅ Pueden tener métodos para convertir a diccionario o string

### Ejemplo:
```python
# models/usuario.py

class Usuario:
    """Modelo que representa un usuario del sistema"""
    
    def __init__(self, id: int, nombre: str, email: str, edad: int):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.edad = edad
    
    def es_mayor_de_edad(self) -> bool:
        """Validación simple del modelo"""
        return self.edad >= 18
    
    def to_dict(self) -> dict:
        """Convierte el usuario a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'edad': self.edad
        }
    
    def __str__(self) -> str:
        """Representación en string del usuario"""
        return f"Usuario({self.nombre}, {self.email})"
```

---

## ⚙️ 2. SERVICES (Servicios)

### ¿Qué son?
Los **servicios** contienen la **lógica de negocio**. Aquí van las operaciones complejas, cálculos, validaciones avanzadas y reglas del negocio.

### Reglas:
- ✅ Contienen la **lógica de negocio** (cálculos, validaciones complejas)
- ✅ Trabajan con los **modelos**
- ✅ Pueden interactuar con bases de datos o APIs
- ✅ NO manejan la interfaz de usuario
- ✅ Retornan datos procesados

### Ejemplo:
```python
# services/usuario_service.py

from models.usuario import Usuario
from typing import List, Optional

class UsuarioService:
    """Servicio que maneja la lógica de negocio de usuarios"""
    
    def __init__(self):
        # Simulamos una base de datos con una lista
        self.usuarios: List[Usuario] = []
        self.siguiente_id = 1
    
    def crear_usuario(self, nombre: str, email: str, edad: int) -> Usuario:
        """
        Crea un nuevo usuario aplicando validaciones de negocio
        """
        # Validación de negocio: email único
        if self.buscar_por_email(email):
            raise ValueError(f"El email {email} ya está registrado")
        
        # Validación de negocio: edad válida
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años")
        
        # Crear el usuario
        nuevo_usuario = Usuario(self.siguiente_id, nombre, email, edad)
        self.usuarios.append(nuevo_usuario)
        self.siguiente_id += 1
        
        return nuevo_usuario
    
    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        """Busca un usuario por su email"""
        for usuario in self.usuarios:
            if usuario.email == email:
                return usuario
        return None
    
    def obtener_todos(self) -> List[Usuario]:
        """Retorna todos los usuarios"""
        return self.usuarios.copy()
    
    def obtener_mayores_de_edad(self) -> List[Usuario]:
        """Lógica de negocio: filtrar usuarios mayores de edad"""
        return [u for u in self.usuarios if u.es_mayor_de_edad()]
    
    def calcular_edad_promedio(self) -> float:
        """Lógica de negocio: calcular edad promedio"""
        if not self.usuarios:
            return 0.0
        return sum(u.edad for u in self.usuarios) / len(self.usuarios)
    
    def eliminar_usuario(self, id: int) -> bool:
        """Elimina un usuario por su ID"""
        for i, usuario in enumerate(self.usuarios):
            if usuario.id == id:
                self.usuarios.pop(i)
                return True
        return False
```

---

## 🎮 3. CONTROLLERS (Controladores)

### ¿Qué son?
Los **controladores** son el **puente** entre el usuario y los servicios. Manejan las peticiones, llaman a los servicios y presentan los resultados.

### Reglas:
- ✅ Reciben **input del usuario** (consola, web, API)
- ✅ Llaman a los **servicios** para procesar
- ✅ Manejan **errores** y muestran mensajes
- ✅ Formatean la **salida** para el usuario
- ✅ NO contienen lógica de negocio

### Ejemplo:
```python
# controllers/usuario_controller.py

from services.usuario_service import UsuarioService

class UsuarioController:
    """Controlador que maneja las interacciones con el usuario"""
    
    def __init__(self):
        self.service = UsuarioService()
    
    def registrar_usuario(self):
        """Maneja el proceso de registro de un usuario"""
        print("\n=== REGISTRAR NUEVO USUARIO ===")
        
        try:
            # Obtener datos del usuario
            nombre = input("Nombre: ").strip()
            email = input("Email: ").strip()
            edad = int(input("Edad: "))
            
            # Llamar al servicio
            usuario = self.service.crear_usuario(nombre, email, edad)
            
            # Mostrar resultado exitoso
            print(f"✅ Usuario creado exitosamente: {usuario}")
            
        except ValueError as e:
            # Manejar errores de validación
            print(f"❌ Error: {e}")
        except Exception as e:
            # Manejar errores inesperados
            print(f"❌ Error inesperado: {e}")
    
    def listar_usuarios(self):
        """Muestra todos los usuarios registrados"""
        print("\n=== LISTA DE USUARIOS ===")
        
        usuarios = self.service.obtener_todos()
        
        if not usuarios:
            print("No hay usuarios registrados")
            return
        
        for usuario in usuarios:
            print(f"- ID: {usuario.id} | {usuario.nombre} | {usuario.email} | {usuario.edad} años")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de los usuarios"""
        print("\n=== ESTADÍSTICAS ===")
        
        total = len(self.service.obtener_todos())
        mayores = len(self.service.obtener_mayores_de_edad())
        promedio = self.service.calcular_edad_promedio()
        
        print(f"Total de usuarios: {total}")
        print(f"Mayores de edad: {mayores}")
        print(f"Edad promedio: {promedio:.1f} años")
    
    def eliminar_usuario(self):
        """Maneja la eliminación de un usuario"""
        print("\n=== ELIMINAR USUARIO ===")
        
        try:
            id_usuario = int(input("ID del usuario a eliminar: "))
            
            if self.service.eliminar_usuario(id_usuario):
                print(f"✅ Usuario {id_usuario} eliminado exitosamente")
            else:
                print(f"❌ No se encontró usuario con ID {id_usuario}")
                
        except ValueError:
            print("❌ Error: Debes ingresar un número válido")
```

---

## 🚀 4. MAIN (Punto de Entrada)

### ¿Qué es?
El archivo **main.py** es donde inicia tu aplicación. Crea el controlador y maneja el flujo principal.

### Ejemplo:
```python
# main.py

from controllers.usuario_controller import UsuarioController

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*40)
    print("SISTEMA DE GESTIÓN DE USUARIOS")
    print("="*40)
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Ver estadísticas")
    print("4. Eliminar usuario")
    print("5. Salir")
    print("="*40)

def main():
    """Función principal de la aplicación"""
    controller = UsuarioController()
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            controller.registrar_usuario()
        elif opcion == "2":
            controller.listar_usuarios()
        elif opcion == "3":
            controller.mostrar_estadisticas()
        elif opcion == "4":
            controller.eliminar_usuario()
        elif opcion == "5":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    main()
```

---

## 📋 RESUMEN DE RESPONSABILIDADES

| Capa | Responsabilidad | Ejemplo |
|------|----------------|---------|
| **Model** | Estructura de datos | `class Usuario` con atributos |
| **Service** | Lógica de negocio | Validar email único, calcular promedios |
| **Controller** | Interacción con usuario | Mostrar menú, capturar input, mostrar resultados |

---

## ✨ BUENAS PRÁCTICAS

### 1. **Nombres Claros**
```python
# ✅ BIEN
def crear_usuario(nombre: str, email: str) -> Usuario:
    pass

# ❌ MAL
def crear(n, e):
    pass
```

### 2. **Type Hints (Anotaciones de Tipo)**
```python
# ✅ BIEN
def buscar_usuario(id: int) -> Optional[Usuario]:
    pass

# ❌ MAL
def buscar_usuario(id):
    pass
```

### 3. **Docstrings (Documentación)**
```python
# ✅ BIEN
def calcular_total(precio: float, cantidad: int) -> float:
    """
    Calcula el total multiplicando precio por cantidad
    
    Args:
        precio: Precio unitario del producto
        cantidad: Cantidad de productos
    
    Returns:
        Total a pagar
    """
    return precio * cantidad
```

### 4. **Manejo de Errores**
```python
# ✅ BIEN
try:
    edad = int(input("Edad: "))
except ValueError:
    print("Error: Debes ingresar un número")

# ❌ MAL
edad = int(input("Edad: "))  # Puede fallar sin control
```

### 5. **Separación de Responsabilidades**
```python
# ✅ BIEN - Service hace la lógica
class ProductoService:
    def calcular_descuento(self, precio: float) -> float:
        return precio * 0.9

# ✅ BIEN - Controller solo muestra
class ProductoController:
    def mostrar_precio_con_descuento(self):
        precio = self.service.calcular_descuento(100)
        print(f"Precio con descuento: ${precio}")

# ❌ MAL - Controller con lógica de negocio
class ProductoController:
    def mostrar_precio_con_descuento(self):
        precio = 100 * 0.9  # ❌ Lógica en el controller
        print(f"Precio: ${precio}")
```

---

## 🎓 EJERCICIO PRÁCTICO

**Crea un sistema de biblioteca con:**

1. **Model**: `Libro` (id, titulo, autor, año, disponible)
2. **Service**: `BibliotecaService`
   - Agregar libro
   - Prestar libro (cambiar disponible a False)
   - Devolver libro
   - Buscar libros por autor
3. **Controller**: `BibliotecaController`
   - Menú interactivo
   - Registrar libro
   - Prestar/devolver libro
   - Listar libros disponibles

---

## 🔑 PUNTOS CLAVE PARA RECORDAR

1. **Model** = Solo datos y métodos simples
2. **Service** = Toda la lógica de negocio
3. **Controller** = Interacción con el usuario
4. **Separación clara** = Código más fácil de mantener y entender
5. **Cada clase tiene UNA responsabilidad principal**

---

## 📚 RECURSOS ADICIONALES

- **PEP 8**: Guía de estilo de Python
- **Type Hints**: PEP 484
- **Docstrings**: PEP 257

---

**¡Recuerda!** 🎯
> "Un código bien organizado es un código fácil de entender, mantener y escalar"
