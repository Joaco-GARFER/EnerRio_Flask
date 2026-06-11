# =============================================================
#  app/repositorio/recorrida_dao.py — Acceso a datos: Recorrida
# =============================================================

from app.repositorio.conexion import obtener_db
from app.modelos.recorrida import Recorrida, EstadoRecorrida
from app.modelos.inspeccion import Inspeccion, EstadoInspeccion


# ------ RECORRIDAS ------

def obtener_todas() -> list[Recorrida]:
    """Retorna todas las recorridas, las más recientes primero."""
    db = obtener_db()
    filas = db.execute(
        "SELECT * FROM recorrida ORDER BY fecha_inicio DESC"
    ).fetchall()
    return [Recorrida.desde_fila(f) for f in filas]


def obtener_por_id(recorrida_id: int) -> Recorrida | None:
    """Busca una recorrida por ID e incluye sus inspecciones."""
    db = obtener_db()
    fila = db.execute(
        "SELECT * FROM recorrida WHERE id = ?", (recorrida_id,)
    ).fetchone()

    if not fila:
        return None

    recorrida = Recorrida.desde_fila(fila)

    # Cargamos las inspecciones de esta recorrida
    # Este es el equivalente Python de "List<Inspeccion>" en Java:
    # llenamos la lista del objeto Recorrida con sus inspecciones.
    recorrida.inspecciones = obtener_inspecciones_de(recorrida_id)
    return recorrida


def obtener_en_curso() -> Recorrida | None:
    """Retorna la recorrida actualmente en curso (si existe)."""
    db = obtener_db()
    fila = db.execute(
        "SELECT * FROM recorrida WHERE estado = 'en_curso' LIMIT 1"
    ).fetchone()
    return Recorrida.desde_fila(fila) if fila else None


def guardar(recorrida: Recorrida) -> Recorrida:
    """Inserta una recorrida nueva."""
    db = obtener_db()
    cursor = db.execute(
        """
        INSERT INTO recorrida (fecha_inicio, fecha_fin, estado, observaciones, operador_id)
        VALUES (?, ?, ?, ?, ?)
        """,
        (recorrida.fecha_inicio, recorrida.fecha_fin,
         recorrida.estado.value, recorrida.observaciones,
         recorrida.operador_id)
    )
    db.commit()
    recorrida.id = cursor.lastrowid
    return recorrida


def actualizar(recorrida: Recorrida) -> bool:
    """Actualiza el estado y datos de una recorrida (ej: al finalizarla)."""
    db = obtener_db()
    cursor = db.execute(
        """
        UPDATE recorrida
        SET fecha_fin = ?, estado = ?, observaciones = ?
        WHERE id = ?
        """,
        (recorrida.fecha_fin, recorrida.estado.value,
         recorrida.observaciones, recorrida.id)
    )
    db.commit()
    return cursor.rowcount > 0


# ------ INSPECCIONES ------

def guardar_inspeccion(inspeccion: Inspeccion) -> Inspeccion:
    """Guarda una inspección nueva asociada a una recorrida."""
    db = obtener_db()
    cursor = db.execute(
        """
        INSERT INTO inspeccion (fecha_hora, estado, descripcion, recorrida_id, equipo_id)
        VALUES (?, ?, ?, ?, ?)
        """,
        (inspeccion.fecha_hora, inspeccion.estado.value,
         inspeccion.descripcion, inspeccion.recorrida_id,
         inspeccion.equipo_id)
    )
    db.commit()
    inspeccion.id = cursor.lastrowid
    return inspeccion


def obtener_inspecciones_de(recorrida_id: int) -> list[Inspeccion]:
    """Retorna todas las inspecciones de una recorrida específica."""
    db = obtener_db()
    filas = db.execute(
        "SELECT * FROM inspeccion WHERE recorrida_id = ? ORDER BY fecha_hora",
        (recorrida_id,)
    ).fetchall()
    return [Inspeccion.desde_fila(f) for f in filas]


def obtener_historial_equipo(equipo_id: int) -> list[dict]:
    """
    Retorna el historial de inspecciones de un equipo con datos del contexto.

    Usamos JOIN para traer datos de múltiples tablas en una sola consulta.
    En lugar de hacer 3 consultas separadas, SQLite nos da todo junto.

    Returns:
        Lista de dicts con datos de inspección + recorrida + operador.
    """
    db = obtener_db()
    filas = db.execute(
        """
        SELECT
            i.id,
            i.fecha_hora,
            i.estado,
            i.descripcion,
            r.id           AS recorrida_id,
            r.fecha_inicio AS recorrida_fecha,
            o.nombre       AS operador_nombre,
            o.legajo       AS operador_legajo
        FROM inspeccion i
        JOIN recorrida r ON i.recorrida_id = r.id
        JOIN operador  o ON r.operador_id  = o.id
        WHERE i.equipo_id = ?
        ORDER BY i.fecha_hora DESC
        """,
        (equipo_id,)
    ).fetchall()

    # Convertimos cada fila a un dict normal (sqlite3.Row a dict)
    return [dict(fila) for fila in filas]