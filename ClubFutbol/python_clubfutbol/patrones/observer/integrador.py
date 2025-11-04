"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/observer
Fecha: 2025-11-04 17:19:11
Archivos integrados: 3
"""

# === __init__.py ===
"""
Patrón Observer.
"""

from .observer import Observer, MedicoObserver
from .observable import Observable

__all__ = ["Observer", "MedicoObserver", "Observable"]


# === observable.py ===
"""
Patrón Observer: Interface Observable
Define la interfaz para los objetos observables.
"""

from abc import ABC, abstractmethod
from typing import List
from .observer import Observer


class Observable(ABC):
    """
    Interfaz abstracta para objetos observables.
    """

    def __init__(self) -> None:
        """Inicializa la lista de observadores."""
        self._observadores: List[Observer] = []

    @abstractmethod
    def agregar_observador(self, observador: Observer) -> None:
        """
        Agrega un observador.
        
        Args:
            observador: Observador a agregar
        """
        pass

    @abstractmethod
    def eliminar_observador(self, observador: Observer) -> None:
        """
        Elimina un observador.
        
        Args:
            observador: Observador a eliminar
        """
        pass

    @abstractmethod
    def notificar_observadores(self, mensaje: str) -> None:
        """
        Notifica a todos los observadores.
        
        Args:
            mensaje: Mensaje a enviar
        """
        pass


# === observer.py ===
"""
Patrón Observer: Interface Observer
Define la interfaz para los observadores.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...entidades.jugador import Jugador


class Observer(ABC):
    """
    Interfaz abstracta para observadores.
    """

    @abstractmethod
    def actualizar(self, jugador: 'Jugador', mensaje: str) -> None:
        """
        Método llamado cuando el observable notifica un cambio.
        
        Args:
            jugador: Jugador que genera la notificación
            mensaje: Mensaje de notificación
        """
        pass


class MedicoObserver(Observer):
    """
    Observador concreto que representa al médico del club.
    Recibe notificaciones cuando un jugador se lesiona.
    """

    def __init__(self, nombre: str) -> None:
        """
        Inicializa el médico observador.
        
        Args:
            nombre: Nombre del médico
        """
        self._nombre: str = nombre

    @property
    def nombre(self) -> str:
        """Retorna el nombre del médico."""
        return self._nombre

    def actualizar(self, jugador: 'Jugador', mensaje: str) -> None:
        """
        Recibe notificación de lesión de un jugador.
        
        Args:
            jugador: Jugador lesionado
            mensaje: Detalles de la lesión
        """
        print(f"\n🩺 NOTIFICACIÓN MÉDICA - Dr. {self._nombre}")
        print(f"   Jugador: {jugador.nombre}")
        print(f"   {mensaje}")
        print(f"   → Iniciando protocolo de atención inmediata...")

    def __str__(self) -> str:
        """Representación en cadena del médico."""
        return f"Dr. {self._nombre} - Médico del Club"


