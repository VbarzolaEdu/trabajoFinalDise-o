"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/entidades
Fecha: 2025-11-04 17:19:11
Archivos integrados: 4
"""

# === __init__.py ===
"""
Módulo de entidades del dominio.
"""

from .jugador import Jugador, Delantero, Defensor, Mediocampista, Arquero
from .equipo import Equipo
from .lesion import Lesion

__all__ = [
    "Jugador",
    "Delantero",
    "Defensor",
    "Mediocampista",
    "Arquero",
    "Equipo",
    "Lesion",
]


# === equipo.py ===
"""
Módulo de entidades: Equipo
Define la clase Equipo para agrupar jugadores.
"""

from typing import List, Optional
from .jugador import Jugador


class Equipo:
    """
    Representa un equipo dentro del club.
    """

    def __init__(self, nombre: str, categoria: str) -> None:
        """
        Inicializa un equipo.
        
        Args:
            nombre: Nombre del equipo
            categoria: Categoría del equipo (ej: Primera División, Reserva)
        """
        self._nombre: str = nombre
        self._categoria: str = categoria
        self._jugadores: List[Jugador] = []

    @property
    def nombre(self) -> str:
        """Retorna el nombre del equipo."""
        return self._nombre

    @property
    def categoria(self) -> str:
        """Retorna la categoría del equipo."""
        return self._categoria

    @property
    def jugadores(self) -> List[Jugador]:
        """Retorna la lista de jugadores del equipo."""
        return self._jugadores.copy()

    def agregar_jugador(self, jugador: Jugador) -> None:
        """
        Agrega un jugador al equipo.
        
        Args:
            jugador: Jugador a agregar
        """
        if jugador not in self._jugadores:
            self._jugadores.append(jugador)

    def eliminar_jugador(self, jugador: Jugador) -> None:
        """
        Elimina un jugador del equipo.
        
        Args:
            jugador: Jugador a eliminar
        """
        if jugador in self._jugadores:
            self._jugadores.remove(jugador)

    def obtener_jugador_por_nombre(self, nombre: str) -> Optional[Jugador]:
        """
        Busca un jugador por su nombre.
        
        Args:
            nombre: Nombre del jugador a buscar
            
        Returns:
            El jugador si se encuentra, None en caso contrario
        """
        for jugador in self._jugadores:
            if jugador.nombre == nombre:
                return jugador
        return None

    def jugadores_lesionados(self) -> List[Jugador]:
        """
        Retorna la lista de jugadores lesionados.
        
        Returns:
            Lista de jugadores lesionados
        """
        return [j for j in self._jugadores if j.lesionado]

    def jugadores_disponibles(self) -> List[Jugador]:
        """
        Retorna la lista de jugadores disponibles (no lesionados).
        
        Returns:
            Lista de jugadores disponibles
        """
        return [j for j in self._jugadores if not j.lesionado]

    def __str__(self) -> str:
        """Representación en cadena del equipo."""
        info = f"Equipo: {self._nombre} ({self._categoria})\n"
        info += f"Total de jugadores: {len(self._jugadores)}\n"
        info += f"Disponibles: {len(self.jugadores_disponibles())}\n"
        info += f"Lesionados: {len(self.jugadores_lesionados())}\n"
        return info


# === jugador.py ===
"""
Módulo de entidades: Jugador
Define la clase base Jugador y sus especializaciones según posición.
"""

from __future__ import annotations
from typing import TYPE_CHECKING, List
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from ..patrones.observer.observer import Observer


class Jugador(ABC):
    """
    Clase abstracta base para representar un jugador del club.
    Actúa como Subject en el patrón Observer.
    """

    def __init__(self, nombre: str, edad: int, posicion: str) -> None:
        """
        Inicializa un jugador.
        
        Args:
            nombre: Nombre completo del jugador
            edad: Edad del jugador
            posicion: Posición en la que juega
        """
        self._nombre: str = nombre
        self._edad: int = edad
        self._posicion: str = posicion
        self._velocidad: int = 50
        self._fuerza: int = 50
        self._tecnica: int = 50
        self._lesionado: bool = False
        self._observadores: List[Observer] = []

    @property
    def nombre(self) -> str:
        """Retorna el nombre del jugador."""
        return self._nombre

    @property
    def edad(self) -> int:
        """Retorna la edad del jugador."""
        return self._edad

    @property
    def posicion(self) -> str:
        """Retorna la posición del jugador."""
        return self._posicion

    @property
    def velocidad(self) -> int:
        """Retorna el atributo velocidad."""
        return self._velocidad

    @velocidad.setter
    def velocidad(self, valor: int) -> None:
        """Establece el atributo velocidad."""
        self._velocidad = max(0, min(100, valor))

    @property
    def fuerza(self) -> int:
        """Retorna el atributo fuerza."""
        return self._fuerza

    @fuerza.setter
    def fuerza(self, valor: int) -> None:
        """Establece el atributo fuerza."""
        self._fuerza = max(0, min(100, valor))

    @property
    def tecnica(self) -> int:
        """Retorna el atributo técnica."""
        return self._tecnica

    @tecnica.setter
    def tecnica(self, valor: int) -> None:
        """Establece el atributo técnica."""
        self._tecnica = max(0, min(100, valor))

    @property
    def lesionado(self) -> bool:
        """Retorna si el jugador está lesionado."""
        return self._lesionado

    def agregar_observador(self, observador: Observer) -> None:
        """
        Agrega un observador a la lista de notificaciones.
        
        Args:
            observador: Observador a agregar
        """
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer) -> None:
        """
        Elimina un observador de la lista de notificaciones.
        
        Args:
            observador: Observador a eliminar
        """
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, mensaje: str) -> None:
        """
        Notifica a todos los observadores registrados.
        
        Args:
            mensaje: Mensaje a enviar a los observadores
        """
        for observador in self._observadores:
            observador.actualizar(self, mensaje)

    def lesionar(self, tipo_lesion: str, dias_recuperacion: int) -> None:
        """
        Marca al jugador como lesionado y notifica a los observadores.
        
        Args:
            tipo_lesion: Tipo de lesión sufrida
            dias_recuperacion: Días estimados de recuperación
        """
        self._lesionado = True
        mensaje = f"Lesión detectada: {tipo_lesion}. Recuperación estimada: {dias_recuperacion} días."
        self.notificar_observadores(mensaje)

    def recuperar(self) -> None:
        """Marca al jugador como recuperado."""
        self._lesionado = False

    @abstractmethod
    def entrenar(self) -> None:
        """Método abstracto para entrenar al jugador."""
        pass

    def __str__(self) -> str:
        """Representación en cadena del jugador."""
        estado = "LESIONADO" if self._lesionado else "DISPONIBLE"
        return (f"{self._nombre} - {self._posicion} (Edad: {self._edad}) - {estado}\n"
                f"  Velocidad: {self._velocidad}, Fuerza: {self._fuerza}, Técnica: {self._tecnica}")


class Delantero(Jugador):
    """Jugador en posición de delantero."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un delantero.
        
        Args:
            nombre: Nombre del delantero
            edad: Edad del delantero
        """
        super().__init__(nombre, edad, "Delantero")
        self._tecnica = 60  # Los delanteros tienen mejor técnica base

    def entrenar(self) -> None:
        """Entrenamiento específico para delanteros."""
        self._tecnica += 2
        self._velocidad += 1


class Defensor(Jugador):
    """Jugador en posición de defensor."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un defensor.
        
        Args:
            nombre: Nombre del defensor
            edad: Edad del defensor
        """
        super().__init__(nombre, edad, "Defensor")
        self._fuerza = 60  # Los defensores tienen mejor fuerza base

    def entrenar(self) -> None:
        """Entrenamiento específico para defensores."""
        self._fuerza += 2
        self._tecnica += 1


class Mediocampista(Jugador):
    """Jugador en posición de mediocampista."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un mediocampista.
        
        Args:
            nombre: Nombre del mediocampista
            edad: Edad del mediocampista
        """
        super().__init__(nombre, edad, "Mediocampista")
        # Los mediocampistas son balanceados

    def entrenar(self) -> None:
        """Entrenamiento específico para mediocampistas."""
        self._velocidad += 1
        self._fuerza += 1
        self._tecnica += 1


class Arquero(Jugador):
    """Jugador en posición de arquero."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un arquero.
        
        Args:
            nombre: Nombre del arquero
            edad: Edad del arquero
        """
        super().__init__(nombre, edad, "Arquero")
        self._fuerza = 55  # Los arqueros tienen buena fuerza

    def entrenar(self) -> None:
        """Entrenamiento específico para arqueros."""
        self._fuerza += 1
        self._velocidad += 1


# === lesion.py ===
"""
Módulo de entidades: Lesión
Define la clase para representar lesiones de jugadores.
"""

from datetime import datetime, timedelta
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .jugador import Jugador


class Lesion:
    """
    Representa una lesión sufrida por un jugador.
    """

    def __init__(
        self,
        jugador: 'Jugador',
        tipo: str,
        dias_recuperacion: int,
        descripcion: str = ""
    ) -> None:
        """
        Inicializa una lesión.
        
        Args:
            jugador: Jugador que sufre la lesión
            tipo: Tipo de lesión (ej: muscular, fractura, esguince)
            dias_recuperacion: Días estimados de recuperación
            descripcion: Descripción adicional de la lesión
        """
        self._jugador: 'Jugador' = jugador
        self._tipo: str = tipo
        self._dias_recuperacion: int = dias_recuperacion
        self._descripcion: str = descripcion
        self._fecha_lesion: datetime = datetime.now()
        self._fecha_alta_estimada: datetime = self._fecha_lesion + timedelta(days=dias_recuperacion)
        self._tratamiento: str = ""

    @property
    def jugador(self) -> 'Jugador':
        """Retorna el jugador lesionado."""
        return self._jugador

    @property
    def tipo(self) -> str:
        """Retorna el tipo de lesión."""
        return self._tipo

    @property
    def dias_recuperacion(self) -> int:
        """Retorna los días de recuperación."""
        return self._dias_recuperacion

    @property
    def descripcion(self) -> str:
        """Retorna la descripción de la lesión."""
        return self._descripcion

    @property
    def fecha_lesion(self) -> datetime:
        """Retorna la fecha de la lesión."""
        return self._fecha_lesion

    @property
    def fecha_alta_estimada(self) -> datetime:
        """Retorna la fecha estimada de alta."""
        return self._fecha_alta_estimada

    @property
    def tratamiento(self) -> str:
        """Retorna el tratamiento aplicado."""
        return self._tratamiento

    def asignar_tratamiento(self, tratamiento: str) -> None:
        """
        Asigna un tratamiento a la lesión.
        
        Args:
            tratamiento: Descripción del tratamiento
        """
        self._tratamiento = tratamiento

    def __str__(self) -> str:
        """Representación en cadena de la lesión."""
        info = f"Lesión de {self._jugador.nombre}:\n"
        info += f"  Tipo: {self._tipo}\n"
        info += f"  Días de recuperación: {self._dias_recuperacion}\n"
        info += f"  Fecha lesión: {self._fecha_lesion.strftime('%d/%m/%Y')}\n"
        info += f"  Alta estimada: {self._fecha_alta_estimada.strftime('%d/%m/%Y')}\n"
        if self._descripcion:
            info += f"  Descripción: {self._descripcion}\n"
        if self._tratamiento:
            info += f"  Tratamiento: {self._tratamiento}\n"
        return info


