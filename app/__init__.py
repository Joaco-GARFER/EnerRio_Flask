from flask import Flask
from config import configuraciones


def crear_app(entorno="default"):
    app = Flask(__name__)
    app.config.from_object(configuraciones[entorno])

    from app.repositorio.conexion import inicializar_db
    inicializar_db(app)

    from app.rutas.principal import bp_principal
    from app.rutas.equipos import bp_equipos
    from app.rutas.operadores import bp_operadores
    from app.rutas.recorridas import bp_recorridas

    app.register_blueprint(bp_principal)
    app.register_blueprint(bp_equipos, url_prefix="/equipos")
    app.register_blueprint(bp_operadores, url_prefix="/operadores")
    app.register_blueprint(bp_recorridas, url_prefix="/recorridas")

    return app