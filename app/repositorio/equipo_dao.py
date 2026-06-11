from app.repositorio.conexion import obtener_db
from app.modelos.equipo import Equipo


def obtener_todos() -> list[Equipo]:
    db = obtener_db()
    filas = db.execute(
        "SELECT * FROM equipo WHERE activo = 1 ORDER BY nombre"
    ).fetchall()
    return [Equipo.desde_fila(fila) for fila in filas]


def obtener_por_id(equipo_id: int) -> Equipo | None:
    db = obtener_db()
    fila = db.execute(
        "SELECT * FROM equipo WHERE id = ?", (equipo_id,)
    ).fetchone()
    return Equipo.desde_fila(fila) if fila else None


def guardar(equipo: Equipo) -> Equipo:
    db = obtener_db()
    cursor = db.execute(
        """
        INSERT INTO equipo (codigo, nombre, tipo, ubicacion, activo)
        VALUES (?, ?, ?, ?, ?)
        """,
        (equipo.codigo, equipo.nombre, equipo.tipo,
         equipo.ubicacion, int(equipo.activo))
    )
    db.commit()
    equipo.id = cursor.lastrowid
    return equipo


def actualizar(equipo: Equipo) -> bool:
    db = obtener_db()
    cursor = db.execute(
        """
        UPDATE equipo
        SET codigo = ?, nombre = ?, tipo = ?, ubicacion = ?, activo = ?
        WHERE id = ?
        """,
        (equipo.codigo, equipo.nombre, equipo.tipo,
         equipo.ubicacion, int(equipo.activo), equipo.id)
    )
    db.commit()
    return cursor.rowcount > 0


def dar_de_baja(equipo_id: int) -> bool:
    db = obtener_db()
    cursor = db.execute(
        "UPDATE equipo SET activo = 0 WHERE id = ?",
        (equipo_id,)
    )
    db.commit()
    return cursor.rowcount > 0