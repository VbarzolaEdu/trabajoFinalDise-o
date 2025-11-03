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
