# =============================================================
#  app/modelos/recorrida.py — Modelo de datos: Recorrida
# =============================================================

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


class EstadoRecorrida(str, Enum):
    EN_CURSO   = "en_curso"
    FINALIZADA = "finalizada"


@dataclass
class Recorrida:
    """
    Representa una ronda de inspecciones realizada por un operador.

    Una recorrida contiene múltiples inspecciones (una por equipo visitado).
    Tiene un inicio y un fin, y está asociada a un operador específico.

    Attributes:
        operador_id:   ID del operador que realiza la recorrida.
        fecha_inicio:  Cuándo empezó ("2025-06-15 08:00:00").
        fecha_fin:     Cuándo terminó (None si está en curso).
        estado:        "en_curso" o "finalizada".
        observaciones: Notas generales de la recorrida.
        inspecciones:  Lista de inspecciones (cargada desde la BD por el DAO).
        id:            ID en la BD.
    """
    operador_id: int
    fecha_inicio: str
    fecha_fin: Optional[str] = None
    estado: EstadoRecorrida = EstadoRecorrida.EN_CURSO
    observaciones: Optional[str] = None
    id: Optional[int] = None

    # field(default_factory=list) crea una lista vacía NUEVA para cada instancia.
    # NUNCA hacer inspecciones: list = [] como valor por defecto en dataclass:
    # eso compartiría la misma lista entre todos los objetos Recorrida.
    inspecciones: list = field(default_factory=list)

    def esta_en_curso(self) -> bool:
        return self.estado == EstadoRecorrida.EN_CURSO

    def finalizar(self, fecha_fin: str, observaciones: str = None):
        """Marca la recorrida como finalizada."""
        self.fecha_fin = fecha_fin
        self.estado = EstadoRecorrida.FINALIZADA
        if observaciones:
            self.observaciones = observaciones

    def cantidad_anomalias(self) -> int:
        """Cuántas inspecciones registraron observación o problema."""
        return sum(1 for i in self.inspecciones if i.es_anomalia())

    def validar(self) -> list[str]:
        errores = []
        if not self.fecha_inicio:
            errores.append("La fecha de inicio es obligatoria.")
        if not self.operador_id:
            errores.append("La recorrida debe tener un operador asignado.")
        return errores

    def to_dict(self) -> dict:
        return {
            "id":            self.id,
            "operador_id":   self.operador_id,
            "fecha_inicio":  self.fecha_inicio,
            "fecha_fin":     self.fecha_fin,
            "estado":        self.estado.value,
            "observaciones": self.observaciones,
            "inspecciones":  [i.to_dict() for i in self.inspecciones],
        }

    @classmethod
    def desde_fila(cls, fila) -> "Recorrida":
        return cls(
            id=fila["id"],
            operador_id=fila["operador_id"],
            fecha_inicio=fila["fecha_inicio"],
            fecha_fin=fila["fecha_fin"],
            estado=EstadoRecorrida(fila["estado"]),
            observaciones=fila["observaciones"],
        )

    def __str__(self) -> str:
        return f"Recorrida(id={self.id}, operador={self.operador_id}, estado={self.estado.value})"