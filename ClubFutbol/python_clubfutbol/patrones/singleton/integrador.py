"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/singleton
Fecha: 2025-11-04 17:19:11
Archivos integrados: 2
"""

# === __init__.py ===
"""
Patrón Singleton.
"""

from .club_singleton import ClubSingleton

__all__ = ["ClubSingleton"]


# === club_singleton.py ===
"""
Patrón Singleton: Club
Garantiza una única instancia del club en toda la aplicación.
"""

from typing import List, Optional
from ...entidades.equipo import Equipo
from ...entidades.jugador import Jugador


class ClubSingleton:
    """
    Singleton que representa el club de fútbol.
    Garantiza una única instancia centralizada de la gestión del club.
    """

    _instancia: Optional['ClubSingleton'] = None
    _inicializado: bool = False

    def __new__(cls) -> 'ClubSingleton':
        """
        Crea o retorna la única instancia del club.
        
        Returns:
            La instancia única del club
        """
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    def __init__(self) -> None:
        """
        Inicializa el club (solo la primera vez).
        """
        if not ClubSingleton._inicializado:
            self._nombre: str = "Club Deportivo"
            self._equipos: List[Equipo] = []
            ClubSingleton._inicializado = True

    @property
    def nombre(self) -> str:
        """Retorna el nombre del club."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Establece el nombre del club."""
        self._nombre = valor

    @property
    def equipos(self) -> List[Equipo]:
        """Retorna la lista de equipos del club."""
        return self._equipos.copy()

    def agregar_equipo(self, equipo: Equipo) -> None:
        """
        Agrega un equipo al club.
        
        Args:
            equipo: Equipo a agregar
        """
        if equipo not in self._equipos:
            self._equipos.append(equipo)

    def eliminar_equipo(self, equipo: Equipo) -> None:
        """
        Elimina un equipo del club.
        
        Args:
            equipo: Equipo a eliminar
        """
        if equipo in self._equipos:
            self._equipos.remove(equipo)

    def obtener_equipo_por_nombre(self, nombre: str) -> Optional[Equipo]:
        """
        Busca un equipo por su nombre.
        
        Args:
            nombre: Nombre del equipo a buscar
            
        Returns:
            El equipo si se encuentra, None en caso contrario
        """
        for equipo in self._equipos:
            if equipo.nombre == nombre:
                return equipo
        return None

    def obtener_todos_los_jugadores(self) -> List[Jugador]:
        """
        Retorna todos los jugadores de todos los equipos.
        
        Returns:
            Lista con todos los jugadores del club
        """
        jugadores = []
        for equipo in self._equipos:
            jugadores.extend(equipo.jugadores)
        return jugadores

    def jugadores_lesionados(self) -> List[Jugador]:
        """
        Retorna todos los jugadores lesionados del club.
        
        Returns:
            Lista de jugadores lesionados
        """
        return [j for j in self.obtener_todos_los_jugadores() if j.lesionado]

    def __str__(self) -> str:
        """Representación en cadena del club."""
        info = f"=== {self._nombre} ===\n"
        info += f"Equipos: {len(self._equipos)}\n"
        info += f"Total jugadores: {len(self.obtener_todos_los_jugadores())}\n"
        info += f"Jugadores lesionados: {len(self.jugadores_lesionados())}\n"
        return info

    @classmethod
    def resetear_instancia(cls) -> None:
        """
        Resetea la instancia del singleton (útil para testing).
        """
        cls._instancia = None
        cls._inicializado = False


