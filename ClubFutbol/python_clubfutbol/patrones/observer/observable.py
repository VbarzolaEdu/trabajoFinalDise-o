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
