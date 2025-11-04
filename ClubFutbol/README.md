# ⚽ Sistema de Gestión de Club de Fútbol

Este proyecto modela un **Club de Fútbol** que gestiona jugadores, entrenamientos, lesiones y notificaciones internas.  
El objetivo es aplicar **patrones de diseño orientados a objetos** en un dominio práctico y fácil de entender.

---

## 🎯 Objetivo General

Diseñar un sistema modular y extensible que permita:
- Registrar jugadores según su posición (arquero, defensor, delantero, mediocampista).
- Aplicar estrategias de entrenamiento distintas.
- Notificar automáticamente al cuerpo médico ante lesiones.
- Centralizar toda la información del club desde una única instancia.

---

## 🧩 Patrones de Diseño Utilizados

| Patrón | Aplicación en el sistema |
|--------|---------------------------|
| **Singleton** | Controla que exista una única instancia del club (datos globales). |
| **Factory Method** | Crea jugadores según su tipo (delantero, defensor, arquero, mediocampista). |
| **Strategy** | Permite cambiar dinámicamente la estrategia de entrenamiento (Fuerza, Velocidad, Técnica). |
| **Observer** | Notifica al médico cuando un jugador se lesiona. |

---

## 📁 Estructura del Proyecto

```
ClubFutbol/
├── main.py                              # Punto de entrada - Demostración del sistema
├── README.md                            # Documentación del proyecto
├── USER_STORIES.md                      # Historias de usuario
└── python_clubfutbol/                   # Paquete principal
    ├── entidades/                       # Entidades del dominio
    │   ├── jugador.py                   # Clase base Jugador y especializaciones
    │   ├── equipo.py                    # Clase Equipo
    │   └── lesion.py                    # Clase Lesión
    ├── patrones/                        # Implementación de patrones de diseño
    │   ├── singleton/
    │   │   └── club_singleton.py        # Patrón Singleton para el Club
    │   ├── factory/
    │   │   └── jugador_factory.py       # Patrón Factory para crear jugadores
    │   ├── observer/
    │   │   ├── observable.py            # Interfaz Observable
    │   │   └── observer.py              # Interfaz Observer y MedicoObserver
    │   └── strategy/
    │       ├── entrenamiento_strategy.py # Interfaz Strategy
    │       └── impl/
    │           ├── fuerza_strategy.py   # Estrategia de entrenamiento de fuerza
    │           ├── velocidad_strategy.py # Estrategia de entrenamiento de velocidad
    │           └── tecnica_strategy.py  # Estrategia de entrenamiento de técnica
    └── servicios/                       # Capa de servicios
        ├── jugador_service.py           # Lógica de negocio de jugadores
        └── entrenamiento_service.py     # Lógica de negocio de entrenamientos
```

---

## 🚀 Instalación y Ejecución

### Requisitos Previos
- Python 3.8 o superior

### Instalación

1. Clonar el repositorio:
```bash
git clone <url-del-repositorio>
cd ClubFutbol
```

2. (Opcional) Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate     # En Windows
```

### Ejecución

```bash
python main.py
```

El script ejecutará una demostración completa del sistema mostrando:
1. Creación de la instancia única del club (Singleton)
2. Registro de jugadores (Factory Method)
3. Aplicación de diferentes estrategias de entrenamiento (Strategy)
4. Notificaciones de lesiones (Observer)

---

## 💡 Características Principales

### 1️⃣ Gestión de Jugadores
- **Creación dinámica** de jugadores según su posición (delantero, defensor, mediocampista, arquero)
- Cada tipo de jugador tiene **atributos específicos** (velocidad, fuerza, técnica)
- **Seguimiento del estado** de cada jugador (disponible/lesionado)

### 2️⃣ Sistema de Entrenamientos
- **Estrategias intercambiables**: Fuerza, Velocidad, Técnica
- Cada estrategia **mejora diferentes atributos** del jugador
- **Entrenamiento individual** o grupal
- **Validación automática**: No permite entrenar jugadores lesionados

### 3️⃣ Gestión de Lesiones
- **Registro detallado** de lesiones (tipo, días de recuperación, descripción)
- **Notificación automática** al médico del club
- **Control de disponibilidad** para entrenamientos y partidos

### 4️⃣ Club Centralizado
- **Instancia única** que gestiona todos los datos del club
- **Gestión de equipos** y sus jugadores
- **Trazabilidad completa** de eventos

---

## 🔧 Detalles Técnicos

### Patrón Singleton
```python
club = ClubSingleton()
club2 = ClubSingleton()
# club y club2 son la misma instancia
assert club is club2  # True
```

### Patrón Factory Method
```python
jugador_service = JugadorService()
# Crea automáticamente el tipo correcto según el parámetro
delantero = jugador_service.crear_jugador("delantero", "Messi", 36)
arquero = jugador_service.crear_jugador("arquero", "Neuer", 37)
```

### Patrón Strategy
```python
entrenamiento_service = EntrenamientoService()
# Cambia dinámicamente la estrategia
entrenamiento_service.establecer_estrategia(FuerzaStrategy())
entrenamiento_service.entrenar_jugador(jugador)

entrenamiento_service.establecer_estrategia(VelocidadStrategy())
entrenamiento_service.entrenar_jugador(jugador)
```

### Patrón Observer
```python
medico = MedicoObserver("García")
jugador.agregar_observador(medico)
# Cuando el jugador se lesiona, el médico es notificado automáticamente
jugador_service.registrar_lesion(jugador, "Desgarro muscular", 15)
# El médico recibe la notificación instantáneamente
```

---

## 📚 Documentación Adicional

- **[USER_STORIES.md](USER_STORIES.md)**: Historias de usuario detalladas con criterios de aceptación
- **Comentarios en el código**: Cada clase y método está documentado

---

## 🎓 Propósito Educativo

Este proyecto fue desarrollado como material educativo para demostrar:
- Aplicación práctica de **patrones de diseño GoF**
- **Principios SOLID** en programación orientada a objetos
- **Arquitectura en capas** (entidades, servicios, patrones)
- **Buenas prácticas** de programación en Python

---

## 👥 Historias de Usuario

Para ver las historias de usuario detalladas, consulta [USER_STORIES.md](USER_STORIES.md).

### Resumen:
1. **Alta de Jugadores** → Factory Method
2. **Estrategias de Entrenamiento** → Strategy
3. **Notificaciones de Lesión** → Observer
4. **Registro Central del Club** → Singleton

---

## 🛠️ Posibles Extensiones

- Agregar más estrategias de entrenamiento (resistencia, coordinación, etc.)
- Implementar sistema de partidos y estadísticas
- Agregar persistencia de datos (base de datos o archivos)
- Crear interfaz gráfica (GUI)
- Implementar API REST para gestión remota
- Añadir sistema de fichajes y transferencias

---

## 📄 Licencia

Este proyecto es de código abierto y está disponible para fines educativos.

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes, por favor abre un issue primero para discutir lo que te gustaría cambiar.

---

## 📞 Contacto

Para preguntas o sugerencias sobre el proyecto, puedes abrir un issue en el repositorio.

---

**Desarrollado con ⚽ y ☕**
