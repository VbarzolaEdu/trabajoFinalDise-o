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
