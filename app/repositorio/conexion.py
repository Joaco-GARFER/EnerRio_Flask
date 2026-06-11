import sqlite3
import os
from flask import g, current_app


def obtener_db():
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def cerrar_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def inicializar_db(app):
    os.makedirs(os.path.dirname(app.config["DATABASE"]), exist_ok=True)
    with app.app_context():
        _crear_tablas()
    app.teardown_appcontext(cerrar_db)
    print(f"[EnerRío] Base de datos lista en: {app.config['DATABASE']}")


SQL_OPERADOR = """
CREATE TABLE IF NOT EXISTS operador (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre  TEXT    NOT NULL,
    legajo  TEXT    NOT NULL UNIQUE,
    activo  INTEGER NOT NULL DEFAULT 1
);
"""

SQL_EQUIPO = """
CREATE TABLE IF NOT EXISTS equipo (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo    TEXT    NOT NULL UNIQUE,
    nombre    TEXT    NOT NULL,
    tipo      TEXT,
    ubicacion TEXT,
    activo    INTEGER NOT NULL DEFAULT 1
);
"""

SQL_RECORRIDA = """
CREATE TABLE IF NOT EXISTS recorrida (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha_inicio  TEXT    NOT NULL,
    fecha_fin     TEXT,
    estado        TEXT    NOT NULL DEFAULT 'en_curso',
    observaciones TEXT,
    operador_id   INTEGER NOT NULL,
    FOREIGN KEY (operador_id) REFERENCES operador(id)
);
"""

SQL_INSPECCION = """
CREATE TABLE IF NOT EXISTS inspeccion (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha_hora   TEXT    NOT NULL,
    estado       TEXT    NOT NULL,
    descripcion  TEXT,
    recorrida_id INTEGER NOT NULL,
    equipo_id    INTEGER NOT NULL,
    FOREIGN KEY (recorrida_id) REFERENCES recorrida(id),
    FOREIGN KEY (equipo_id)    REFERENCES equipo(id)
);
"""


def _crear_tablas():
    db = obtener_db()
    db.executescript(
        SQL_OPERADOR +
        SQL_EQUIPO +
        SQL_RECORRIDA +
        SQL_INSPECCION
    )
    db.commit()
    print("[EnerRío] Tablas creadas/verificadas correctamente.")