"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy
Fecha: 2025-11-04 17:19:11
Archivos integrados: 2
"""

# === __init__.py ===
"""
Patrón Strategy.
"""

from .entrenamiento_strategy import EntrenamientoStrategy
from .impl.fuerza_strategy import FuerzaStrategy
from .impl.velocidad_strategy import VelocidadStrategy
from .impl.tecnica_strategy import TecnicaStrategy

__all__ = [
    "EntrenamientoStrategy",
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]


# === entrenamiento_strategy.py ===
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


