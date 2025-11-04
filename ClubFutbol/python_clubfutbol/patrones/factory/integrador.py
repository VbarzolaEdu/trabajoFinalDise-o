"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/factory
Fecha: 2025-11-04 17:19:11
Archivos integrados: 2
"""

# === __init__.py ===
"""
Patrón Factory Method.
"""

from .jugador_factory import JugadorFactory

__all__ = ["JugadorFactory"]


# === jugador_factory.py ===
"""
Patrón Factory Method: Jugador Factory
Crea instancias de jugadores según su posición.
"""

from ...entidades.jugador import Jugador, Delantero, Defensor, Mediocampista, Arquero


class JugadorFactory:
    """
    Factory para crear jugadores según su tipo/posición.
    """

    @staticmethod
    def crear_jugador(tipo: str, nombre: str, edad: int) -> Jugador:
        """
        Crea un jugador del tipo especificado.
        
        Args:
            tipo: Tipo de jugador (delantero, defensor, mediocampista, arquero)
            nombre: Nombre del jugador
            edad: Edad del jugador
            
        Returns:
            Instancia del jugador creado
            
        Raises:
            ValueError: Si el tipo de jugador no es válido
        """
        tipo_lower = tipo.lower()
        
        if tipo_lower == "delantero":
            return Delantero(nombre, edad)
        elif tipo_lower == "defensor":
            return Defensor(nombre, edad)
        elif tipo_lower == "mediocampista":
            return Mediocampista(nombre, edad)
        elif tipo_lower == "arquero":
            return Arquero(nombre, edad)
        else:
            raise ValueError(
                f"Tipo de jugador '{tipo}' no válido. "
                f"Opciones: delantero, defensor, mediocampista, arquero"
            )

    @staticmethod
    def crear_delantero(nombre: str, edad: int) -> Delantero:
        """
        Crea un delantero.
        
        Args:
            nombre: Nombre del delantero
            edad: Edad del delantero
            
        Returns:
            Instancia de Delantero
        """
        return Delantero(nombre, edad)

    @staticmethod
    def crear_defensor(nombre: str, edad: int) -> Defensor:
        """
        Crea un defensor.
        
        Args:
            nombre: Nombre del defensor
            edad: Edad del defensor
            
        Returns:
            Instancia de Defensor
        """
        return Defensor(nombre, edad)

    @staticmethod
    def crear_mediocampista(nombre: str, edad: int) -> Mediocampista:
        """
        Crea un mediocampista.
        
        Args:
            nombre: Nombre del mediocampista
            edad: Edad del mediocampista
            
        Returns:
            Instancia de Mediocampista
        """
        return Mediocampista(nombre, edad)

    @staticmethod
    def crear_arquero(nombre: str, edad: int) -> Arquero:
        """
        Crea un arquero.
        
        Args:
            nombre: Nombre del arquero
            edad: Edad del arquero
            
        Returns:
            Instancia de Arquero
        """
        return Arquero(nombre, edad)


