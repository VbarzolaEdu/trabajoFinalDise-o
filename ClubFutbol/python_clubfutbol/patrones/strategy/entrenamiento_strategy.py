"""
Patrón Strategy: Estrategia de Entrenamiento
Define la interfaz para las estrategias de entrenamiento.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...entidades.jugador import Jugador


class EntrenamientoStrategy(ABC):
    """
    Interfaz abstracta para las estrategias de entrenamiento.
    """

    @abstractmethod
    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica el entrenamiento al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        pass

    @abstractmethod
    def descripcion(self) -> str:
        """
        Retorna la descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia de entrenamiento
        """
        pass
