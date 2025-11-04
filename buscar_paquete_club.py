"""
Script para buscar el paquete python_clubfutbol desde el directorio raíz del proyecto.
Incluye funcionalidad para integrar todos los archivos Python en un archivo único llamado integrador_final.py.
Adaptado para el proyecto 'Club de Fútbol'.
"""

import os
import sys
from datetime import datetime


def buscar_paquete(directorio_raiz: str, nombre_paquete: str) -> list:
    """Busca un paquete Python en el directorio raíz y subdirectorios."""
    paquetes_encontrados = []
    for raiz, directorios, archivos in os.walk(directorio_raiz):
        nombre_dir = os.path.basename(raiz)
        if nombre_dir == nombre_paquete:
            if '__init__.py' in archivos:
                paquetes_encontrados.append(raiz)
                print(f"[+] Paquete encontrado: {raiz}")
            else:
                print(f"[!] Directorio encontrado pero no es un paquete Python: {raiz}")
    return paquetes_encontrados


def obtener_archivos_python(directorio: str) -> list:
    """Obtiene todos los archivos Python en un directorio (sin recursión)."""
    archivos_python = []
    try:
        for item in os.listdir(directorio):
            ruta_completa = os.path.join(directorio, item)
            if os.path.isfile(ruta_completa) and item.endswith('.py'):
                if item not in ['integrador.py', 'integrador_final.py']:
                    archivos_python.append(ruta_completa)
    except PermissionError:
        print(f"[!] Sin permisos para leer: {directorio}")
    return sorted(archivos_python)


def obtener_subdirectorios(directorio: str) -> list:
    """Obtiene todos los subdirectorios inmediatos de un directorio."""
    subdirectorios = []
    try:
        for item in os.listdir(directorio):
            ruta_completa = os.path.join(directorio, item)
            if os.path.isdir(ruta_completa):
                if not item.startswith('.') and item not in ['__pycache__', 'venv', '.venv']:
                    subdirectorios.append(ruta_completa)
    except PermissionError:
        print(f"[!] Sin permisos para leer: {directorio}")
    return sorted(subdirectorios)


def leer_contenido_archivo(ruta_archivo: str) -> str:
    """Lee el contenido de un archivo Python."""
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except Exception as error:
        print(f"[!] Error al leer {ruta_archivo}: {error}")
        return f"# Error al leer este archivo: {error}\n"


def crear_archivo_integrador(directorio: str, archivos_python: list) -> bool:
    """Crea un archivo integrador parcial con todos los archivos Python del directorio."""
    if not archivos_python:
        return False

    ruta_integrador = os.path.join(directorio, 'integrador.py')
    try:
        with open(ruta_integrador, 'w', encoding='utf-8') as integrador:
            integrador.write('"""\n')
            integrador.write(f"Integrador generado automáticamente - {directorio}\n")
            integrador.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            integrador.write(f"Archivos integrados: {len(archivos_python)}\n")
            integrador.write('"""\n\n')

            for idx, archivo in enumerate(archivos_python, 1):
                nombre = os.path.basename(archivo)
                integrador.write(f"# === {nombre} ===\n")
                integrador.write(leer_contenido_archivo(archivo))
                integrador.write("\n\n")

        print(f"[OK] Integrador creado: {ruta_integrador}")
        return True
    except Exception as error:
        print(f"[!] Error al crear integrador en {directorio}: {error}")
        return False


def procesar_directorio_recursivo(directorio: str, nivel: int = 0, archivos_totales: list = None) -> list:
    """Procesa un directorio de forma recursiva y acumula todos los archivos Python."""
    if archivos_totales is None:
        archivos_totales = []

    indent = "  " * nivel
    print(f"{indent}[INFO] Procesando: {os.path.basename(directorio)}")

    subdirs = obtener_subdirectorios(directorio)
    for subdir in subdirs:
        procesar_directorio_recursivo(subdir, nivel + 1, archivos_totales)

    archivos_python = obtener_archivos_python(directorio)
    if archivos_python:
        print(f"{indent}[+] {len(archivos_python)} archivos encontrados")
        crear_archivo_integrador(directorio, archivos_python)
        archivos_totales.extend(archivos_python)
    else:
        print(f"{indent}[-] No hay archivos Python aquí")

    return archivos_totales


def crear_integrador_final(directorio_raiz: str, archivos_totales: list) -> bool:
    """Crea el archivo integrador_final.py consolidando todo el código fuente del proyecto."""
    if not archivos_totales:
        print("[!] No hay archivos para integrar.")
        return False

    ruta_final = os.path.join(directorio_raiz, 'integrador_final.py')
    try:
        with open(ruta_final, 'w', encoding='utf-8') as integrador:
            integrador.write('"""\n')
            integrador.write("INTEGRADOR FINAL - CLUB DE FÚTBOL\n")
            integrador.write(f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            integrador.write(f"Total de archivos: {len(archivos_totales)}\n")
            integrador.write('"""\n\n')

            for idx, archivo in enumerate(sorted(archivos_totales), 1):
                nombre = os.path.basename(archivo)
                integrador.write(f"# {'=' * 80}\n")
                integrador.write(f"# ARCHIVO {idx}/{len(archivos_totales)}: {nombre}\n")
                integrador.write(f"# Ruta: {archivo}\n")
                integrador.write(f"# {'=' * 80}\n\n")
                integrador.write(leer_contenido_archivo(archivo))
                integrador.write("\n\n")

        print(f"\n✅ Integrador final creado: {ruta_final}")
        print(f"   Archivos integrados: {len(archivos_totales)}")
        print(f"   Tamaño: {os.path.getsize(ruta_final)/1024:.2f} KB")
        return True
    except Exception as error:
        print(f"[!] Error al crear integrador final: {error}")
        return False


def integrar_arbol_directorios(directorio_raiz: str):
    """Integra todo el árbol de directorios en un único archivo final."""
    print("=" * 80)
    print("INICIANDO INTEGRACIÓN DE PROYECTO CLUB DE FÚTBOL")
    print("=" * 80)

    archivos = procesar_directorio_recursivo(directorio_raiz)
    print("\nCreando archivo integrador_final.py...")
    crear_integrador_final(directorio_raiz, archivos)
    print("\nProceso completado ✅")


def main():
    """Función principal del script."""
    raiz = os.path.dirname(os.path.abspath(__file__))

    if len(sys.argv) > 1:
        comando = sys.argv[1].lower()

        if comando == "integrar":
            if len(sys.argv) > 2:
                destino = sys.argv[2]
                if not os.path.isabs(destino):
                    destino = os.path.join(raiz, destino)
            else:
                destino = raiz

            if not os.path.isdir(destino):
                print(f"[!] El directorio no existe: {destino}")
                return 1

            integrar_arbol_directorios(destino)
            return 0

        elif comando in ["help", "-h", "--help"]:
            print("Uso: python buscar_paquete_club.py [COMANDO] [OPCIONES]")
            print("")
            print("Comandos disponibles:")
            print("  integrar [DIR]    Integra todos los archivos Python desde DIR (por defecto: actual)")
            print("  help              Muestra esta ayuda")
            print("")
            print("Ejemplo:")
            print("  python buscar_paquete_club.py integrar python_clubfutbol")
            return 0

        else:
            print(f"[!] Comando desconocido: {comando}")
            return 1

    # Búsqueda por defecto del paquete principal
    print(f"[INFO] Buscando paquete 'python_clubfutbol' desde: {raiz}\n")
    paquetes = buscar_paquete(raiz, "python_clubfutbol")

    if paquetes:
        print(f"\n[OK] Se encontraron {len(paquetes)} paquete(s):")
        for paquete in paquetes:
            print(f"  - {paquete}")
    else:
        print("[!] No se encontró el paquete python_clubfutbol")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
