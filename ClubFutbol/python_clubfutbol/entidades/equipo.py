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
