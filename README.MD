# ✂️📄🪨 Piedra, Papel o Tijeras — Pygame con Patrones de Diseño

Un proyecto desarrollado en **Python** utilizando **Pygame**, que implementa los patrones de diseño **Chain of Responsibility** y **Command** para una arquitectura flexible, escalable y fácil de mantener.

---

## 👨‍💻 Autor

* Juan Camilo Mosquera Palomino - 20241020120

* Andres Felipe Lopez Martinez - 20241020052

Proyecto educativo desarrollado para demostrar patrones de diseño en Python con Pygame.

**Tecnologías utilizadas:**
- Python 3.8+
- Pygame 2.0+
- PlantUML para diagramas

---

## 🎯 Objetivo del Proyecto

Este juego tiene como meta no solo recrear la clásica dinámica de **Piedra, Papel o Tijeras**, sino también demostrar la aplicación práctica de patrones de diseño orientados a objetos en un entorno interactivo usando Pygame.

El proyecto sirve como ejemplo educativo de cómo estructurar código de manera profesional, facilitando la extensibilidad y el mantenimiento.

---

## 🎮 Características del Juego

- ✨ **Interfaz gráfica atractiva** con assets visuales personalizados
- 🖼️ **Dos fondos diferentes**: uno para la pantalla de inicio y otro durante el juego
- 🎨 **Imágenes animadas** para piedra, papel y tijeras
- 📊 **Sistema de puntuación** con contador de victorias, derrotas y empates
- 🎯 **Sistema de comandos** para todas las acciones del jugador (Patrón Command)
- 🔗 **Cadena de responsabilidad** para determinar ganador/perdedor (Patrón Chain of Responsibility)
- 🎭 **Feedback visual** con colores según el resultado (verde para ganar, rojo para perder)
- 🖱️ **Botones interactivos** con imágenes y diseño moderno

---

---

## 🚀 Cómo Ejecutar

### Requisitos Previos

- Python 3.8 o superior
- Pygame 2.0 o superior

### Instalación

1. **Clona el repositorio:**
```bash
git clone <url-del-repositorio>
cd piedra_papel_tijera
```

2. **Crea un entorno virtual (recomendado):**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Instala las dependencias:**
```bash
pip install pygame
```

4. **Ejecuta el juego:**
```bash
python main.py
```

---

## 🧩 Patrones de Diseño Implementados

### 🔗 1. Chain of Responsibility (Cadena de Responsabilidad)

**Propósito:**  
Permitir que diferentes objetos manejen una petición sin conocer cuál de ellos lo procesará, pasando la solicitud a lo largo de una cadena de manejadores.

**Aplicación en el juego:**  
El patrón se utiliza para determinar el resultado de una partida. Cada manejador (Handler) se encarga de verificar si una jugada específica gana, pierde o empata. Si el manejador no puede determinar el resultado (no es su responsabilidad), pasa la solicitud al siguiente en la cadena.

#### 📋 Estructura del Patrón

**Clase Base - Handler:**
```python
# handlers/base_handler.py
class Handler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, player, computer):
        if self.next_handler:
            return self.next_handler.handle(player, computer)
        return "Empate"
```

**Función de Construcción:**
```python
def build_chain():
    tijeras = TijerasHandler()
    papel = PapelHandler(next_handler=tijeras)
    piedra = PiedraHandler(next_handler=papel)
    return piedra
```

#### 🎯 Handlers Específicos

**1. PiedraHandler** (`handlers/piedra_handler.py`):
```python
class PiedraHandler(Handler):
    def handle(self, player, computer):
        if player == "piedra" and computer == "tijeras":
            return "Ganaste"
        elif player == "piedra" and computer == "papel":
            return "Perdiste"
        elif player == computer:
            return "Empate"
        return super().handle(player, computer)
```
- Maneja cuando el jugador elige "piedra"
- Gana contra "tijeras"
- Pierde contra "papel"
- Pasa al siguiente si no aplica

**2. PapelHandler** (`handlers/papel_handler.py`):
```python
class PapelHandler(Handler):
    def handle(self, player, computer):
        if player == "papel" and computer == "piedra":
            return "Ganaste"
        elif player == "papel" and computer == "tijeras":
            return "Perdiste"
        elif player == computer:
            return "Empate"
        return super().handle(player, computer)
```
- Maneja cuando el jugador elige "papel"
- Gana contra "piedra"
- Pierde contra "tijeras"
- Pasa al siguiente si no aplica

**3. TijerasHandler** (`handlers/tijeras_handler.py`):
```python
class TijerasHandler(Handler):
    def handle(self, player, computer):
        if player == "tijeras" and computer == "papel":
            return "Ganaste"
        elif player == "tijeras" and computer == "piedra":
            return "Perdiste"
        elif player == computer:
            return "Empate"
        return super().handle(player, computer)
```
- Maneja cuando el jugador elige "tijeras"
- Gana contra "papel"
- Pierde contra "piedra"
- Retorna "Empate" si ambos eligieron lo mismo

#### 📍 Ubicación en el Código

- **Construcción de la cadena**: `game.py` línea 42
  ```python
  self.chain = build_chain()
  ```

- **Uso de la cadena**: `game.py` línea 149-150
  ```python
  self.result_text = self.chain.handle(self.player_choice, self.computer_choice)
  ```

#### 📊 Diagrama UML - Chain of Responsibility

![Chain of Responsibility Pattern](./out/chain_of_responsibility/Chain%20of%20Responsibility%20-%20Piedra%20Papel%20Tijeras.png)

**Ver diagrama completo:** [chain_of_responsibility.puml](chain_of_responsibility.puml)

**Flujo de la cadena:**
1. **Game** construye la cadena y la usa para determinar resultados
2. La cadena se construye: `piedra → papel → tijeras`
3. Cada handler procesa solo su responsabilidad específica
4. Si un handler no puede procesar, pasa al siguiente
5. El último handler retorna "Empate" como caso por defecto

---

### 🕹️ 2. Command (Comando)

**Propósito:**  
Encapsular una acción o comando como un objeto, permitiendo parametrizar clientes con diferentes solicitudes, hacer undo/redo y manejar acciones de forma desacoplada.

**Aplicación en el juego:**  
Cada acción del jugador (elegir piedra, papel o tijeras, reiniciar, salir) se implementa como un comando independiente. Esto permite agregar fácilmente nuevas acciones sin modificar el flujo principal del juego y facilita la extensión del sistema.

#### 📋 Estructura del Patrón

**Clase Base - Command:**
```python
# commands/base_command.py
class Command:
    def execute(self) -> str:
        raise NotImplementedError("Subclase debe implementar este método.")
```

#### 🎯 Comandos Implementados

**1. ChooseMoveCommand** (`commands/choose_move.py`):
```python
class ChooseMoveCommand(Command):
    def __init__(self, game, move):
        self.game = game
        self.move = move

    def execute(self):
        self.game.player_move(self.move)
```
- Encapsula la elección de un movimiento (piedra, papel o tijeras)
- Ejecuta `game.player_move(move)` que procesa la jugada

**2. RestartGameCommand** (`commands/restart_game.py`):
```python
class RestartGameCommand(Command):
    def __init__(self, game):
        self.game = game

    def execute(self):
        self.game.restart()
```
- Reinicia el estado del juego
- Resetea puntuación y selecciones

**3. ExitGameCommand** (`commands/exit_game.py`):
```python
class ExitGameCommand(Command):
    def __init__(self, game):
        self.game = game

    def execute(self):
        self.game.exit()
```
- Cierra el juego de forma controlada
- Establece `running = False`

#### 📍 Ubicación en el Código

**Invocación de comandos**: `game.py` líneas 169-178

```python
def handle_mouse_button(self, pos):
    for key, rect in self.buttons.items():
        if rect.collidepoint(pos):
            if key in ["piedra", "papel", "tijeras"]:
                cmd = ChooseMoveCommand(self, key)
                cmd.execute()
            elif key == "reiniciar":
                RestartGameCommand(self).execute()
            elif key == "salir":
                ExitGameCommand(self).execute()
```

#### 📊 Diagrama UML - Command Pattern

![Command Pattern](./out/command_pattern/Command%20Pattern%20-%20Piedra%20Papel%20Tijeras.png)

**Ver diagrama completo:** [command_pattern.puml](command_pattern.puml)

**Flujo del patrón:**
1. **Command** define la interfaz con el método `execute()`
2. Tres comandos concretos implementan acciones específicas:
   - **ChooseMoveCommand**: Encapsula la elección de movimiento y ejecuta `player_move()`
   - **RestartGameCommand**: Encapsula el reinicio y ejecuta `restart()`
   - **ExitGameCommand**: Encapsula la salida y ejecuta `exit()`
3. **Game** actúa como receptor que contiene la lógica de negocio
4. `handle_mouse_button()` crea y ejecuta comandos según el botón clickeado
5. El invocador está desacoplado del receptor

## 🎓 Beneficios de los Patrones Implementados

### 🔗 Chain of Responsibility

| Beneficio | Descripción |
|-----------|-------------|
| **Desacoplamiento** | Los objetos no necesitan conocer la cadena completa |
| **Flexibilidad** | Fácil agregar o reordenar handlers en la cadena |
| **Responsabilidad única** | Cada handler maneja solo su caso específico |
| **Extensibilidad** | Agregar nuevas reglas sin modificar código existente |
| **Mantenibilidad** | Código más limpio y fácil de entender |

### 🕹️ Command Pattern

| Beneficio | Descripción |
|-----------|-------------|
| **Encapsulación** | Las acciones están encapsuladas como objetos independientes |
| **Desacoplamiento** | El invocador no conoce los detalles de ejecución |
| **Extensibilidad** | Fácil agregar nuevos comandos sin modificar game loop |
| **Testabilidad** | Cada comando puede probarse de forma independiente |
| **Flexibilidad** | Facilita implementar undo/redo, macros, logs en el futuro |
| **Parametrización** | Los comandos pueden ser pasados como parámetros |
