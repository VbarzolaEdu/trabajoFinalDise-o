# ⚽ Sistema de Gestión de Club de Fútbol

Este proyecto modela un **Club de Fútbol** que gestiona jugadores, entrenamientos, lesiones y notificaciones internas.  
El objetivo es aplicar **patrones de diseño orientados a objetos** en un dominio práctico y fácil de entender.

---

## 🎯 Objetivo General

Diseñar un sistema modular y extensible que permita:
- Registrar jugadores según su posición (arquero, defensor, delantero).
- Aplicar estrategias de entrenamiento distintas.
- Notificar automáticamente al cuerpo médico ante lesiones.
- Centralizar toda la información del club desde una única instancia.

---

## 🧩 Patrones de Diseño Utilizados

| Patrón | Aplicación en el sistema |
|--------|---------------------------|
| **Singleton** | Controla que exista una única instancia del club (datos globales). |
| **Factory Method** | Crea jugadores según su tipo (delantero, defensor, arquero). |
| **Strategy** | Permite cambiar dinámicamente la estrategia de entrenamiento. |
| **Observer** | Notifica al médico cuando un jugador se lesiona. |

---

## 👥 Historias de Usuario

### 1️⃣ Alta de Jugadores
**Como** entrenador  
**quiero** registrar jugadores indicando su posición  
**para** que el sistema los clasifique automáticamente según su tipo.  

📘 *Patrón aplicado:* `Factory Method`

---

### 2️⃣ Estrategias de Entrenamiento
**Como** preparador físico  
**quiero** aplicar diferentes estrategias de entrenamiento  
**para** mejorar los atributos de los jugadores según el objetivo del día.  

📘 *Patrón aplicado:* `Strategy`

---

### 3️⃣ Notificaciones de Lesión
**Como** médico del club  
**quiero** ser notificado automáticamente cuando un jugador se lesiona  
**para** poder intervenir rápidamente y registrar su tratamiento.  

📘 *Patrón aplicado:* `Observer`

---

### 4️⃣ Registro Central del Club
**Como** presidente  
**quiero** que exista una única instancia de gestión del club  
**para** mantener consistencia en los datos de jugadores, entrenadores y médicos.  

📘 *Patrón aplicado:* `Singleton`
