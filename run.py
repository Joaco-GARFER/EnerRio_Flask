# =============================================================
#  run.py — Punto de entrada de EnerRío
# =============================================================
#
#  Este es el archivo que ejecutamos para iniciar el servidor:
#       python run.py
#
#  Su responsabilidad es MUY pequeña a propósito:
#  solo crea la app y la pone a correr.
#  Toda la configuración real vive dentro del paquete /app.
#
#  ¿Por qué no poner todo acá?
#  Porque si mezclamos configuración, rutas y lógica en un
#  solo archivo, en pocas semanas se vuelve imposible de leer.
# =============================================================

from app import crear_app

# crear_app() es una función que construye y configura Flask.
# Este patrón se llama "Application Factory" y es el estándar
# profesional en Flask: permite crear múltiples instancias
# (una para desarrollo, otra para tests, otra para producción)
# sin duplicar código.
app = crear_app()

if __name__ == "__main__":
    # debug=True activa dos cosas muy útiles en desarrollo:
    #   1. Recarga automática: si cambiás un .py, el servidor
    #      se reinicia solo sin que tengas que detenerlo.
    #   2. Debugger interactivo: si hay un error, el navegador
    #      muestra exactamente dónde falló y por qué.
    #
    # IMPORTANTE: debug=True NUNCA debe usarse en producción.
    # Cuando el sistema esté listo para usuarios reales,
    # esto se cambia a debug=False.
    app.run(debug=True)