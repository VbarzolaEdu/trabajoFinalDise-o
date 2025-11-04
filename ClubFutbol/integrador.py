"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol
Fecha: 2025-11-04 17:19:11
Archivos integrados: 1
"""

# === main.py ===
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


