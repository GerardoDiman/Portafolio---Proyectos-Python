# 🎮 Juego del Ahorcado

Un juego clásico del ahorcado implementado en Python con interfaz de consola. Adivina la palabra secreta letra por letra antes de quedarte sin vidas.

```
    _    _   _   ___   ____    ___    _    ____    ___ 
   / \  | | | | / _ \ |  _ \  / __|  / \  |  _ \  / _ \ 
  / _ \ | |_| || | | || |_) || |    / _ \ | | | || | | |
 / ___ \|  _  || |_| ||  _ < | |___/ ___ \| |_| || |_| |
/_/   \_\_| |_| \___/ |_| \_\ \____/_/   \_\____/ \___/ 
```

## 📋 Descripción

Este proyecto es una implementación del clásico juego del ahorcado en Python. El jugador debe adivinar una palabra secreta letra por letra, con un máximo de 6 intentos fallidos. El juego incluye:

- 🎯 Más de 400 palabras en español
- 🎨 Representación visual ASCII del ahorcado
- ✅ Validación de entrada de usuario
- 🔄 Control de letras ya adivinadas
- 🏆 Mensajes de victoria y derrota

## 🚀 Características

- **Amplio diccionario**: Incluye más de 400 palabras en español de diferentes categorías
- **Interfaz visual**: Dibujos ASCII que muestran el progreso del ahorcado
- **Validación robusta**: Control de entradas inválidas y letras duplicadas
- **Feedback claro**: Mensajes informativos sobre el estado del juego
- **Sistema de vidas**: 6 oportunidades para adivinar la palabra completa

## 📁 Estructura del Proyecto

```
Ahorcado - Juego/
│
├── ahorcado.py          # Archivo principal con la lógica del juego
├── dibujos.py           # Contiene los dibujos ASCII del ahorcado y el logo
├── diccionario.py       # Lista de palabras disponibles para el juego
└── README.md            # Este archivo
```

## 🛠️ Requisitos

- Python 3.6 o superior
- No se requieren bibliotecas externas (solo módulos estándar de Python)

## 💻 Instalación y Uso

1. **Clona o descarga el proyecto**:
   ```bash
   git clone <url-del-repositorio>
   cd "Ahorcado - Juego"
   ```

2. **Ejecuta el juego**:
   ```bash
   python ahorcado.py
   ```

3. **¡Juega!**:
   - Ingresa una letra cuando se te solicite
   - Intenta adivinar la palabra completa antes de quedarte sin vidas
   - ¡Diviértete!

## 🎮 Cómo Jugar

1. Al iniciar el juego, se selecciona aleatoriamente una palabra del diccionario
2. Verás guiones bajos (`_`) que representan cada letra de la palabra
3. Ingresa una letra para adivinar
4. Si la letra está en la palabra, se revelará en su posición
5. Si la letra no está, perderás una vida y el dibujo del ahorcado avanzará
6. Ganas si adivinas todas las letras antes de quedarte sin vidas
7. Pierdes si el dibujo del ahorcado se completa (0 vidas restantes)

## 📝 Reglas del Juego

- ✅ Solo puedes ingresar **una letra** a la vez
- ✅ Solo se aceptan **letras del alfabeto** (a-z)
- ⚠️ Las letras repetidas no te hacen perder vidas, pero se te avisará
- ⚠️ Tienes **6 vidas** en total
- 🏆 Ganas al completar la palabra
- 💀 Pierdes al quedarte sin vidas

## 🎯 Ejemplo de Juego

```
*************** 6 VIDAS RESTANTES ***************
  +---+
  |   |
      |
      |
      |
      |
=========
_ _ _ _ _ _ _

Adivina una letra: a

*************** 6 VIDAS RESTANTES ***************
  +---+
  |   |
      |
      |
      |
      |
=========
_ a _ a _ a

Adivina una letra: e

*************** 5 VIDAS RESTANTES ***************
  +---+
  |   |
  O   |
      |
      |
      |
=========
¡Oops! La letra 'e' no forma parte de la palabra secreta.
_ a _ a _ a
```

## 🔧 Detalles Técnicos

### `ahorcado.py`
Contiene la lógica principal del juego:
- Función `juego_del_ahorcado()`: Controla el flujo del juego
- Gestión de vidas y estado del juego
- Validación de entrada del usuario
- Control de letras adivinadas usando `set()`
- Lógica de victoria y derrota

### `dibujos.py`
Almacena los elementos visuales:
- `dibujos_ahorcado`: Lista con 7 estados del dibujo (de 6 vidas a 0)
- `logo`: Banner ASCII del título del juego

### `diccionario.py`
Contiene:
- Lista `palabras`: Más de 400 palabras en español organizadas alfabéticamente
- Categorías variadas: objetos, lugares, profesiones, conceptos, animales, etc.

## 🎨 Características del Código

- ✨ Código limpio y bien comentado
- 🔄 Uso eficiente de estructuras de datos (sets para letras adivinadas)
- 🛡️ Validación robusta de entrada
- 📊 Feedback claro al usuario en cada turno
- 🎯 Lógica modular y fácil de mantener

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si deseas mejorar el juego:

1. Haz un fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Haz commit de tus cambios (`git commit -m 'Agrega nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## 💡 Ideas para Mejoras Futuras

- [ ] Agregar niveles de dificultad (palabras cortas, medianas, largas)
- [ ] Implementar un sistema de puntuación
- [ ] Agregar categorías temáticas (animales, países, deportes, etc.)
- [ ] Crear una interfaz gráfica con Tkinter o Pygame
- [ ] Agregar un modo multijugador
- [ ] Guardar estadísticas de partidas ganadas/perdidas
- [ ] Agregar pistas opcionales

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo y personal.

## 👨‍💻 Autor

**Dimancio**

---

¡Disfruta jugando al Ahorcado! 🎉
