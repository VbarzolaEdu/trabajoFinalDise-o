"""
Estrategia concreta: Entrenamiento de Técnica
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class TecnicaStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la técnica.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de técnica al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"⚽ Entrenamiento de TÉCNICA para {jugador.nombre}")
        jugador.tecnica += 5
        print(f"   Técnica: +5 → {jugador.tecnica}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Técnica: +5 Técnica"
