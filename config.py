# =============================================================
#  config.py — Configuración centralizada de EnerRío
# =============================================================
#
#  Centralizar la configuración en un solo lugar tiene una
#  ventaja enorme: cuando algo cambia (la ruta de la BD,
#  una clave secreta, el modo debug), lo cambiamos en UN
#  solo archivo y el resto del sistema se adapta solo.
#
#  Este patrón de clases de configuración es estándar en
#  proyectos Flask profesionales.
# =============================================================

import os

# os.path.abspath(__file__) → ruta absoluta de este archivo
# os.path.dirname(...)      → carpeta donde está este archivo
# Nos da la raíz del proyecto sin importar dónde lo instalen.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Config:
    """
    Configuración base compartida por todos los entornos.

    Atributos que Flask usa internamente:
    - SECRET_KEY: clave para firmar cookies y tokens de seguridad.
      En producción debe ser un string largo y aleatorio,
      nunca hardcodeado en el código fuente.
    - DATABASE: ruta al archivo SQLite.
    """

    # SECRET_KEY: Flask la usa para proteger sesiones y formularios.
    # os.environ.get(...) intenta leer una variable de entorno del sistema.
    # Si no existe, usa el valor por defecto (el string después de la coma).
    # En producción: se define como variable de entorno real, nunca en código.
    SECRET_KEY = os.environ.get("SECRET_KEY", "enerrio-dev-key-cambiar-en-produccion")

    # Ruta completa al archivo de la base de datos SQLite.
    # os.path.join construye la ruta de forma compatible con
    # Windows (\) y Linux/Mac (/) automáticamente.
    DATABASE = os.path.join(BASE_DIR, "recursos", "enerrio.db")


class DesarrolloConfig(Config):
    """Configuración para desarrollo local (la que usamos ahora)."""
    DEBUG = True
    TESTING = False


class PruebasConfig(Config):
    """Configuración para tests automáticos (usa BD en memoria)."""
    DEBUG = False
    TESTING = True
    # ":memory:" es una BD SQLite temporal que vive en RAM.
    # Perfecta para tests: no deja archivos y empieza limpia cada vez.
    DATABASE = ":memory:"


class ProduccionConfig(Config):
    """Configuración para el sistema en uso real."""
    DEBUG = False
    TESTING = False


# Diccionario que mapea nombres a clases de configuración.
# crear_app() lo usa para elegir la configuración correcta.
configuraciones = {
    "desarrollo": DesarrolloConfig,
    "pruebas": PruebasConfig,
    "produccion": ProduccionConfig,
    "default": DesarrolloConfig,  # la que se usa si no se especifica
}