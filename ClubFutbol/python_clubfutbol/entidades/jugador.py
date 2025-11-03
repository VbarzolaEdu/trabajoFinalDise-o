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
