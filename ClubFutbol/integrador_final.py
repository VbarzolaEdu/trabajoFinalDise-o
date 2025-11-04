"""
INTEGRADOR FINAL - CLUB DE FÚTBOL
Fecha de generación: 2025-11-04 17:19:11
Total de archivos: 23
"""

# ================================================================================
# ARCHIVO 1/23: main.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/main.py
# ================================================================================

"""
Sistema de Gestión de Club de Fútbol
Demostración de patrones de diseño: Singleton, Factory, Strategy, Observer
"""

from python_clubfutbol.patrones.singleton.club_singleton import ClubSingleton
from python_clubfutbol.patrones.observer.observer import MedicoObserver
from python_clubfutbol.patrones.strategy.impl.fuerza_strategy import FuerzaStrategy
from python_clubfutbol.patrones.strategy.impl.velocidad_strategy import VelocidadStrategy
from python_clubfutbol.patrones.strategy.impl.tecnica_strategy import TecnicaStrategy
from python_clubfutbol.entidades.equipo import Equipo
from python_clubfutbol.servicios.jugador_service import JugadorService
from python_clubfutbol.servicios.entrenamiento_service import EntrenamientoService


def imprimir_separador(titulo: str = "") -> None:
    """Imprime un separador visual."""
    print("\n" + "=" * 70)
    if titulo:
        print(f"  {titulo}")
        print("=" * 70)


def imprimir_estado_jugador(jugador) -> None:
    """Imprime el estado de un jugador."""
    print(f"\n{jugador}")


def main() -> None:
    """
    Función principal que demuestra el funcionamiento del sistema.
    """
    print("⚽" * 35)
    print("  SISTEMA DE GESTIÓN DE CLUB DE FÚTBOL")
    print("⚽" * 35)
    
    # =====================================================================
    # 1️⃣ PATRÓN SINGLETON: Crear instancia única del club
    # =====================================================================
    imprimir_separador("1️⃣ PATRÓN SINGLETON - Instancia Única del Club")
    
    club = ClubSingleton()
    club.nombre = "Club Atlético Python"
    print(f"\n✅ Club creado: {club.nombre}")
    
    # Verificar que es singleton
    club2 = ClubSingleton()
    print(f"✅ Verificación Singleton: club y club2 son la misma instancia: {club is club2}")
    
    # =====================================================================
    # 2️⃣ CREAR EQUIPO Y SERVICIOS
    # =====================================================================
    imprimir_separador("2️⃣ Configuración Inicial")
    
    equipo_principal = Equipo("Primera División", "Profesional")
    club.agregar_equipo(equipo_principal)
    print(f"\n✅ Equipo creado y agregado al club: {equipo_principal.nombre}")
    
    # Servicios
    jugador_service = JugadorService()
    entrenamiento_service = EntrenamientoService()
    print("✅ Servicios inicializados")
    
    # =====================================================================
    # 3️⃣ PATRÓN OBSERVER: Crear médico observador
    # =====================================================================
    imprimir_separador("3️⃣ PATRÓN OBSERVER - Registro de Médico")
    
    medico = MedicoObserver("García")
    print(f"\n✅ Médico registrado: {medico}")
    
    # =====================================================================
    # 4️⃣ PATRÓN FACTORY: Crear jugadores
    # =====================================================================
    imprimir_separador("4️⃣ PATRÓN FACTORY - Alta de Jugadores")
    
    print("\n📝 Creando jugadores con Factory Method...")
    
    # Crear jugadores de diferentes posiciones
    jugadores_datos = [
        ("delantero", "Lionel Messi", 36),
        ("delantero", "Cristiano Ronaldo", 38),
        ("mediocampista", "Luka Modric", 38),
        ("mediocampista", "Kevin De Bruyne", 32),
        ("defensor", "Sergio Ramos", 37),
        ("defensor", "Virgil van Dijk", 32),
        ("arquero", "Manuel Neuer", 37),
    ]
    
    jugadores = []
    for tipo, nombre, edad in jugadores_datos:
        jugador = jugador_service.crear_jugador(tipo, nombre, edad)
        jugador_service.registrar_jugador_en_equipo(jugador, equipo_principal, medico)
        jugadores.append(jugador)
        print(f"   ✓ {jugador.posicion}: {jugador.nombre} (Edad: {jugador.edad})")
    
    print(f"\n✅ Total de jugadores registrados: {len(jugadores)}")
    
    # =====================================================================
    # 5️⃣ MOSTRAR ESTADO INICIAL
    # =====================================================================
    imprimir_separador("5️⃣ Estado Inicial de los Jugadores")
    
    for jugador in jugadores[:3]:  # Mostrar solo algunos
        imprimir_estado_jugador(jugador)
    
    # =====================================================================
    # 6️⃣ PATRÓN STRATEGY: Entrenamientos
    # =====================================================================
    imprimir_separador("6️⃣ PATRÓN STRATEGY - Entrenamientos")
    
    # Entrenamiento de Fuerza
    print("\n🏋️ DÍA 1: Entrenamiento de Fuerza")
    print("-" * 70)
    entrenamiento_service.establecer_estrategia(FuerzaStrategy())
    entrenamiento_service.entrenar_jugador(jugadores[0])  # Messi
    entrenamiento_service.entrenar_jugador(jugadores[4])  # Ramos
    
    imprimir_estado_jugador(jugadores[0])
    imprimir_estado_jugador(jugadores[4])
    
    # Entrenamiento de Velocidad
    print("\n\n🏃 DÍA 2: Entrenamiento de Velocidad")
    print("-" * 70)
    entrenamiento_service.establecer_estrategia(VelocidadStrategy())
    entrenamiento_service.entrenar_jugador(jugadores[1])  # Cristiano
    entrenamiento_service.entrenar_jugador(jugadores[2])  # Modric
    
    imprimir_estado_jugador(jugadores[1])
    imprimir_estado_jugador(jugadores[2])
    
    # Entrenamiento de Técnica
    print("\n\n⚽ DÍA 3: Entrenamiento de Técnica")
    print("-" * 70)
    entrenamiento_service.establecer_estrategia(TecnicaStrategy())
    entrenamiento_service.entrenar_jugador(jugadores[3])  # De Bruyne
    
    imprimir_estado_jugador(jugadores[3])
    
    # =====================================================================
    # 7️⃣ PATRÓN OBSERVER: Notificación de lesión
    # =====================================================================
    imprimir_separador("7️⃣ PATRÓN OBSERVER - Notificación de Lesión")
    
    print("\n⚠️  EVENTO: Un jugador sufre una lesión durante el entrenamiento")
    print("-" * 70)
    
    # Registrar lesión (esto notificará automáticamente al médico)
    jugador_lesionado = jugadores[0]  # Messi
    lesion = jugador_service.registrar_lesion(
        jugador_lesionado,
        "Desgarro muscular",
        15,
        "Desgarro en el músculo isquiotibial derecho"
    )
    
    print(f"\n📋 Registro de lesión:")
    print(lesion)
    
    imprimir_estado_jugador(jugador_lesionado)
    
    # =====================================================================
    # 8️⃣ ENTRENAMIENTO CON JUGADOR LESIONADO
    # =====================================================================
    imprimir_separador("8️⃣ Intento de Entrenar Jugador Lesionado")
    
    print("\n🚫 Intentando entrenar a un jugador lesionado...")
    entrenamiento_service.establecer_estrategia(FuerzaStrategy())
    entrenamiento_service.entrenar_jugador(jugador_lesionado)
    
    # =====================================================================
    # 9️⃣ ENTRENAMIENTO GRUPAL
    # =====================================================================
    imprimir_separador("9️⃣ Entrenamiento Grupal del Equipo")
    
    entrenamiento_service.establecer_estrategia(TecnicaStrategy())
    entrenamiento_service.entrenar_equipo(equipo_principal.jugadores)
    
    # =====================================================================
    # 🔟 ESTADO FINAL DEL CLUB
    # =====================================================================
    imprimir_separador("🔟 Estado Final del Club")
    
    print(f"\n{club}")
    print(f"{equipo_principal}")
    
    print("\n📊 Jugadores Disponibles:")
    for jugador in equipo_principal.jugadores_disponibles():
        print(f"   ✓ {jugador.nombre} - {jugador.posicion}")
    
    print("\n🏥 Jugadores Lesionados:")
    for jugador in equipo_principal.jugadores_lesionados():
        print(f"   ✗ {jugador.nombre} - {jugador.posicion}")
    
    # =====================================================================
    # RESUMEN DE PATRONES UTILIZADOS
    # =====================================================================
    imprimir_separador("✨ Resumen de Patrones Aplicados")
    
    print("""
    ✅ SINGLETON: 
       - Una única instancia del Club que gestiona todos los datos
       - Verificado con: club is club2 → True
    
    ✅ FACTORY METHOD: 
       - Creación de jugadores según su tipo (delantero, defensor, etc.)
       - JugadorFactory encapsula la lógica de creación
    
    ✅ STRATEGY: 
       - Diferentes estrategias de entrenamiento (Fuerza, Velocidad, Técnica)
       - Cambio dinámico de estrategia sin modificar el servicio
    
    ✅ OBSERVER: 
       - Médico recibe notificaciones automáticas cuando un jugador se lesiona
       - Demostrado con la lesión de {0}
    """.format(jugador_lesionado.nombre))
    
    print("=" * 70)
    print("  🎯 DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()


# ================================================================================
# ARCHIVO 2/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/__init__.py
# ================================================================================

"""
Paquete principal del sistema de gestión de Club de Fútbol.
"""

__version__ = "1.0.0"
__author__ = "Club Deportivo Python"


# ================================================================================
# ARCHIVO 3/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/entidades/__init__.py
# ================================================================================

"""
Módulo de entidades del dominio.
"""

from .jugador import Jugador, Delantero, Defensor, Mediocampista, Arquero
from .equipo import Equipo
from .lesion import Lesion

__all__ = [
    "Jugador",
    "Delantero",
    "Defensor",
    "Mediocampista",
    "Arquero",
    "Equipo",
    "Lesion",
]


# ================================================================================
# ARCHIVO 4/23: equipo.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/entidades/equipo.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 5/23: jugador.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/entidades/jugador.py
# ================================================================================

"""
Módulo de entidades: Jugador
Define la clase base Jugador y sus especializaciones según posición.
"""

from __future__ import annotations
from typing import TYPE_CHECKING, List
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from ..patrones.observer.observer import Observer


class Jugador(ABC):
    """
    Clase abstracta base para representar un jugador del club.
    Actúa como Subject en el patrón Observer.
    """

    def __init__(self, nombre: str, edad: int, posicion: str) -> None:
        """
        Inicializa un jugador.
        
        Args:
            nombre: Nombre completo del jugador
            edad: Edad del jugador
            posicion: Posición en la que juega
        """
        self._nombre: str = nombre
        self._edad: int = edad
        self._posicion: str = posicion
        self._velocidad: int = 50
        self._fuerza: int = 50
        self._tecnica: int = 50
        self._lesionado: bool = False
        self._observadores: List[Observer] = []

    @property
    def nombre(self) -> str:
        """Retorna el nombre del jugador."""
        return self._nombre

    @property
    def edad(self) -> int:
        """Retorna la edad del jugador."""
        return self._edad

    @property
    def posicion(self) -> str:
        """Retorna la posición del jugador."""
        return self._posicion

    @property
    def velocidad(self) -> int:
        """Retorna el atributo velocidad."""
        return self._velocidad

    @velocidad.setter
    def velocidad(self, valor: int) -> None:
        """Establece el atributo velocidad."""
        self._velocidad = max(0, min(100, valor))

    @property
    def fuerza(self) -> int:
        """Retorna el atributo fuerza."""
        return self._fuerza

    @fuerza.setter
    def fuerza(self, valor: int) -> None:
        """Establece el atributo fuerza."""
        self._fuerza = max(0, min(100, valor))

    @property
    def tecnica(self) -> int:
        """Retorna el atributo técnica."""
        return self._tecnica

    @tecnica.setter
    def tecnica(self, valor: int) -> None:
        """Establece el atributo técnica."""
        self._tecnica = max(0, min(100, valor))

    @property
    def lesionado(self) -> bool:
        """Retorna si el jugador está lesionado."""
        return self._lesionado

    def agregar_observador(self, observador: Observer) -> None:
        """
        Agrega un observador a la lista de notificaciones.
        
        Args:
            observador: Observador a agregar
        """
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer) -> None:
        """
        Elimina un observador de la lista de notificaciones.
        
        Args:
            observador: Observador a eliminar
        """
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, mensaje: str) -> None:
        """
        Notifica a todos los observadores registrados.
        
        Args:
            mensaje: Mensaje a enviar a los observadores
        """
        for observador in self._observadores:
            observador.actualizar(self, mensaje)

    def lesionar(self, tipo_lesion: str, dias_recuperacion: int) -> None:
        """
        Marca al jugador como lesionado y notifica a los observadores.
        
        Args:
            tipo_lesion: Tipo de lesión sufrida
            dias_recuperacion: Días estimados de recuperación
        """
        self._lesionado = True
        mensaje = f"Lesión detectada: {tipo_lesion}. Recuperación estimada: {dias_recuperacion} días."
        self.notificar_observadores(mensaje)

    def recuperar(self) -> None:
        """Marca al jugador como recuperado."""
        self._lesionado = False

    @abstractmethod
    def entrenar(self) -> None:
        """Método abstracto para entrenar al jugador."""
        pass

    def __str__(self) -> str:
        """Representación en cadena del jugador."""
        estado = "LESIONADO" if self._lesionado else "DISPONIBLE"
        return (f"{self._nombre} - {self._posicion} (Edad: {self._edad}) - {estado}\n"
                f"  Velocidad: {self._velocidad}, Fuerza: {self._fuerza}, Técnica: {self._tecnica}")


class Delantero(Jugador):
    """Jugador en posición de delantero."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un delantero.
        
        Args:
            nombre: Nombre del delantero
            edad: Edad del delantero
        """
        super().__init__(nombre, edad, "Delantero")
        self._tecnica = 60  # Los delanteros tienen mejor técnica base

    def entrenar(self) -> None:
        """Entrenamiento específico para delanteros."""
        self._tecnica += 2
        self._velocidad += 1


class Defensor(Jugador):
    """Jugador en posición de defensor."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un defensor.
        
        Args:
            nombre: Nombre del defensor
            edad: Edad del defensor
        """
        super().__init__(nombre, edad, "Defensor")
        self._fuerza = 60  # Los defensores tienen mejor fuerza base

    def entrenar(self) -> None:
        """Entrenamiento específico para defensores."""
        self._fuerza += 2
        self._tecnica += 1


class Mediocampista(Jugador):
    """Jugador en posición de mediocampista."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un mediocampista.
        
        Args:
            nombre: Nombre del mediocampista
            edad: Edad del mediocampista
        """
        super().__init__(nombre, edad, "Mediocampista")
        # Los mediocampistas son balanceados

    def entrenar(self) -> None:
        """Entrenamiento específico para mediocampistas."""
        self._velocidad += 1
        self._fuerza += 1
        self._tecnica += 1


class Arquero(Jugador):
    """Jugador en posición de arquero."""

    def __init__(self, nombre: str, edad: int) -> None:
        """
        Inicializa un arquero.
        
        Args:
            nombre: Nombre del arquero
            edad: Edad del arquero
        """
        super().__init__(nombre, edad, "Arquero")
        self._fuerza = 55  # Los arqueros tienen buena fuerza

    def entrenar(self) -> None:
        """Entrenamiento específico para arqueros."""
        self._fuerza += 1
        self._velocidad += 1


# ================================================================================
# ARCHIVO 6/23: lesion.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/entidades/lesion.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 7/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/__init__.py
# ================================================================================

"""
Módulo de patrones de diseño.
"""

from .singleton.club_singleton import ClubSingleton
from .factory.jugador_factory import JugadorFactory
from .observer.observer import Observer, MedicoObserver
from .observer.observable import Observable
from .strategy.entrenamiento_strategy import EntrenamientoStrategy
from .strategy.impl.fuerza_strategy import FuerzaStrategy
from .strategy.impl.velocidad_strategy import VelocidadStrategy
from .strategy.impl.tecnica_strategy import TecnicaStrategy

__all__ = [
    "ClubSingleton",
    "JugadorFactory",
    "Observer",
    "MedicoObserver",
    "Observable",
    "EntrenamientoStrategy",
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]


# ================================================================================
# ARCHIVO 8/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/factory/__init__.py
# ================================================================================

"""
Patrón Factory Method.
"""

from .jugador_factory import JugadorFactory

__all__ = ["JugadorFactory"]


# ================================================================================
# ARCHIVO 9/23: jugador_factory.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/factory/jugador_factory.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 10/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/observer/__init__.py
# ================================================================================

"""
Patrón Observer.
"""

from .observer import Observer, MedicoObserver
from .observable import Observable

__all__ = ["Observer", "MedicoObserver", "Observable"]


# ================================================================================
# ARCHIVO 11/23: observable.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/observer/observable.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 12/23: observer.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/observer/observer.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 13/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/singleton/__init__.py
# ================================================================================

"""
Patrón Singleton.
"""

from .club_singleton import ClubSingleton

__all__ = ["ClubSingleton"]


# ================================================================================
# ARCHIVO 14/23: club_singleton.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/singleton/club_singleton.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 15/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/__init__.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 16/23: entrenamiento_strategy.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/entrenamiento_strategy.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 17/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/impl/__init__.py
# ================================================================================

"""
Implementaciones concretas de estrategias de entrenamiento.
"""

from .fuerza_strategy import FuerzaStrategy
from .velocidad_strategy import VelocidadStrategy
from .tecnica_strategy import TecnicaStrategy

__all__ = [
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]


# ================================================================================
# ARCHIVO 18/23: fuerza_strategy.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/impl/fuerza_strategy.py
# ================================================================================

"""
Estrategia concreta: Entrenamiento de Fuerza
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class FuerzaStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la fuerza.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de fuerza al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"💪 Entrenamiento de FUERZA para {jugador.nombre}")
        jugador.fuerza += 5
        jugador.velocidad -= 1  # Pequeña pérdida de velocidad
        print(f"   Fuerza: +5 → {jugador.fuerza}")
        print(f"   Velocidad: -1 → {jugador.velocidad}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Fuerza: +5 Fuerza, -1 Velocidad"


# ================================================================================
# ARCHIVO 19/23: tecnica_strategy.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/impl/tecnica_strategy.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 20/23: velocidad_strategy.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/impl/velocidad_strategy.py
# ================================================================================

"""
Estrategia concreta: Entrenamiento de Velocidad
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class VelocidadStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la velocidad.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de velocidad al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"⚡ Entrenamiento de VELOCIDAD para {jugador.nombre}")
        jugador.velocidad += 5
        jugador.fuerza -= 1  # Pequeña pérdida de fuerza
        print(f"   Velocidad: +5 → {jugador.velocidad}")
        print(f"   Fuerza: -1 → {jugador.fuerza}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Velocidad: +5 Velocidad, -1 Fuerza"


# ================================================================================
# ARCHIVO 21/23: __init__.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/servicios/__init__.py
# ================================================================================

"""
Módulo de servicios de negocio.
"""

from .jugador_service import JugadorService
from .entrenamiento_service import EntrenamientoService

__all__ = [
    "JugadorService",
    "EntrenamientoService",
]


# ================================================================================
# ARCHIVO 22/23: entrenamiento_service.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/servicios/entrenamiento_service.py
# ================================================================================

"""
Servicio de gestión de entrenamientos
Orquesta la lógica de negocio relacionada con entrenamientos.
"""

from typing import List
from ..entidades.jugador import Jugador
from ..patrones.strategy.entrenamiento_strategy import EntrenamientoStrategy


class EntrenamientoService:
    """
    Servicio para gestionar entrenamientos aplicando el patrón Strategy.
    """

    def __init__(self) -> None:
        """Inicializa el servicio de entrenamientos."""
        self._estrategia: EntrenamientoStrategy | None = None

    def establecer_estrategia(self, estrategia: EntrenamientoStrategy) -> None:
        """
        Establece la estrategia de entrenamiento a utilizar.
        
        Args:
            estrategia: Estrategia de entrenamiento
        """
        self._estrategia = estrategia

    def entrenar_jugador(self, jugador: Jugador) -> None:
        """
        Entrena a un jugador con la estrategia establecida.
        
        Args:
            jugador: Jugador a entrenar
            
        Raises:
            ValueError: Si no se ha establecido una estrategia
        """
        if not self._estrategia:
            raise ValueError("No se ha establecido una estrategia de entrenamiento")
        
        if jugador.lesionado:
            print(f"⚠️  {jugador.nombre} está lesionado y no puede entrenar")
            return
        
        self._estrategia.entrenar(jugador)

    def entrenar_equipo(self, jugadores: List[Jugador]) -> None:
        """
        Entrena a un grupo de jugadores con la estrategia establecida.
        
        Args:
            jugadores: Lista de jugadores a entrenar
            
        Raises:
            ValueError: Si no se ha establecido una estrategia
        """
        if not self._estrategia:
            raise ValueError("No se ha establecido una estrategia de entrenamiento")
        
        print(f"\n📋 Iniciando sesión de entrenamiento: {self._estrategia.descripcion()}")
        print(f"   Jugadores: {len(jugadores)}")
        print("-" * 60)
        
        entrenados = 0
        lesionados = 0
        
        for jugador in jugadores:
            if jugador.lesionado:
                lesionados += 1
                print(f"⚠️  {jugador.nombre} está lesionado - NO ENTRENA")
            else:
                self._estrategia.entrenar(jugador)
                entrenados += 1
        
        print("-" * 60)
        print(f"✅ Entrenamiento completado: {entrenados} jugadores entrenados, {lesionados} lesionados\n")

    def entrenar_con_estrategia(
        self,
        jugador: Jugador,
        estrategia: EntrenamientoStrategy
    ) -> None:
        """
        Entrena a un jugador con una estrategia específica sin cambiar la estrategia actual.
        
        Args:
            jugador: Jugador a entrenar
            estrategia: Estrategia a aplicar
        """
        if jugador.lesionado:
            print(f"⚠️  {jugador.nombre} está lesionado y no puede entrenar")
            return
        
        estrategia.entrenar(jugador)


# ================================================================================
# ARCHIVO 23/23: jugador_service.py
# Ruta: /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/servicios/jugador_service.py
# ================================================================================

"""
Servicio de gestión de jugadores
Orquesta la lógica de negocio relacionada con jugadores.
"""

from typing import List, Optional
from ..entidades.jugador import Jugador
from ..entidades.equipo import Equipo
from ..entidades.lesion import Lesion
from ..patrones.factory.jugador_factory import JugadorFactory
from ..patrones.observer.observer import Observer


class JugadorService:
    """
    Servicio para gestionar operaciones relacionadas con jugadores.
    """

    def __init__(self) -> None:
        """Inicializa el servicio de jugadores."""
        self._factory = JugadorFactory()

    def crear_jugador(self, tipo: str, nombre: str, edad: int) -> Jugador:
        """
        Crea un jugador usando el factory.
        
        Args:
            tipo: Tipo de jugador
            nombre: Nombre del jugador
            edad: Edad del jugador
            
        Returns:
            Jugador creado
        """
        return self._factory.crear_jugador(tipo, nombre, edad)

    def registrar_jugador_en_equipo(
        self,
        jugador: Jugador,
        equipo: Equipo,
        observador: Optional[Observer] = None
    ) -> None:
        """
        Registra un jugador en un equipo y opcionalmente le asigna un observador.
        
        Args:
            jugador: Jugador a registrar
            equipo: Equipo donde se registra
            observador: Observador opcional (médico)
        """
        equipo.agregar_jugador(jugador)
        if observador:
            jugador.agregar_observador(observador)

    def registrar_lesion(
        self,
        jugador: Jugador,
        tipo_lesion: str,
        dias_recuperacion: int,
        descripcion: str = ""
    ) -> Lesion:
        """
        Registra una lesión de un jugador.
        
        Args:
            jugador: Jugador lesionado
            tipo_lesion: Tipo de lesión
            dias_recuperacion: Días de recuperación
            descripcion: Descripción adicional
            
        Returns:
            Objeto Lesion creado
        """
        lesion = Lesion(jugador, tipo_lesion, dias_recuperacion, descripcion)
        jugador.lesionar(tipo_lesion, dias_recuperacion)
        return lesion

    def recuperar_jugador(self, jugador: Jugador) -> None:
        """
        Marca a un jugador como recuperado.
        
        Args:
            jugador: Jugador a recuperar
        """
        jugador.recuperar()

    def listar_jugadores_por_posicion(
        self,
        jugadores: List[Jugador],
        posicion: str
    ) -> List[Jugador]:
        """
        Filtra jugadores por posición.
        
        Args:
            jugadores: Lista de jugadores
            posicion: Posición a filtrar
            
        Returns:
            Lista de jugadores de la posición especificada
        """
        return [j for j in jugadores if j.posicion.lower() == posicion.lower()]

    def obtener_estadisticas_jugador(self, jugador: Jugador) -> dict:
        """
        Obtiene las estadísticas de un jugador.
        
        Args:
            jugador: Jugador del cual obtener estadísticas
            
        Returns:
            Diccionario con las estadísticas
        """
        return {
            "nombre": jugador.nombre,
            "edad": jugador.edad,
            "posicion": jugador.posicion,
            "velocidad": jugador.velocidad,
            "fuerza": jugador.fuerza,
            "tecnica": jugador.tecnica,
            "lesionado": jugador.lesionado,
            "promedio": (jugador.velocidad + jugador.fuerza + jugador.tecnica) / 3
        }


