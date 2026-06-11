from app.repositorio.conexion import obtener_db
from app.modelos.operador import Operador


def obtener_todos() -> list[Operador]:
    db = obtener_db()
    filas = db.execute(
        "SELECT * FROM operador WHERE activo = 1 ORDER BY nombre"
    ).fetchall()
    return [Operador.desde_fila(f) for f in filas]


def obtener_por_id(operador_id: int) -> Operador | None:
    db = obtener_db()
    fila = db.execute(
        "SELECT * FROM operador WHERE id = ?", (operador_id,)
    ).fetchone()
    return Operador.desde_fila(fila) if fila else None


def obtener_por_legajo(legajo: str) -> Operador | None:
    db = obtener_db()
    fila = db.execute(
        "SELECT * FROM operador WHERE legajo = ?", (legajo,)
    ).fetchone()
    return Operador.desde_fila(fila) if fila else None


def guardar(operador: Operador) -> Operador:
    db = obtener_db()
    cursor = db.execute(
        "INSERT INTO operador (nombre, legajo, activo) VALUES (?, ?, ?)",
        (operador.nombre, operador.legajo, int(operador.activo))
    )
    db.commit()
    operador.id = cursor.lastrowid
    return operador


def actualizar(operador: Operador) -> bool:
    db = obtener_db()
    cursor = db.execute(
        "UPDATE operador SET nombre = ?, legajo = ?, activo = ? WHERE id = ?",
        (operador.nombre, operador.legajo, int(operador.activo), operador.id)
    )
    db.commit()
    return cursor.rowcount > 0