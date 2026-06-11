# =============================================================
#  app/modelos/inspeccion.py — Modelo de datos: Inspección
# =============================================================

from dataclasses import dataclass
from typing import Optional
from enum import Enum


class EstadoInspeccion(str, Enum):
    """
    Estados posibles de una inspección.

    Usamos un Enum en lugar de strings libres porque:
    - Evita errores de tipeo ("normal" vs "Normal" vs "NORMAL")
    - El IDE puede autocompletar los valores
    - Es fácil ver todos los estados posibles de un vistazo
    - (str, Enum) hace que Flask pueda serializarlo a JSON directamente
    """
    NORMAL      = "normal"
    OBSERVACION = "observacion"
    PROBLEMA    = "problema"


@dataclass
class Inspeccion:
    """
    Registro de la evaluación de un equipo durante una recorrida.

    Es la entidad central del sistema: captura qué operador
    revisó qué equipo, cuándo, y en qué estado lo encontró.

    Attributes:
        recorrida_id: ID de la recorrida a la que pertenece.
        equipo_id:    ID del equipo inspeccionado.
        estado:       Estado observado (normal/observacion/problema).
        fecha_hora:   Momento de la inspección ("2025-06-15 08:45:00").
        descripcion:  Detalle de la anomalía (obligatorio si estado ≠ normal).
        id:           ID en la BD.
    """
    recorrida_id: int
    equipo_id: int
    estado: EstadoInspeccion
    fecha_hora: str
    descripcion: Optional[str] = None
    id: Optional[int] = None

    def validar(self) -> list[str]:
        errores = []

        if not self.fecha_hora:
            errores.append("La fecha y hora de la inspección son obligatorias.")

        # Si hay problema u observación, la descripción es obligatoria
        if self.estado in (EstadoInspeccion.OBSERVACION, EstadoInspeccion.PROBLEMA):
            if not self.descripcion or not self.descripcion.strip():
                errores.append(
                    f"La descripción es obligatoria cuando el estado es "
                    f"'{self.estado.value}'."
                )

        return errores

    def es_anomalia(self) -> bool:
        """Retorna True si la inspección registró algo que no es normal."""
        return self.estado != EstadoInspeccion.NORMAL

    def to_dict(self) -> dict:
        return {
            "id":           self.id,
            "recorrida_id": self.recorrida_id,
            "equipo_id":    self.equipo_id,
            "estado":       self.estado.value,  # .value → el string ("normal", etc.)
            "descripcion":  self.descripcion,
            "fecha_hora":   self.fecha_hora,
        }

    @classmethod
    def desde_fila(cls, fila) -> "Inspeccion":
        return cls(
            id=fila["id"],
            recorrida_id=fila["recorrida_id"],
            equipo_id=fila["equipo_id"],
            estado=EstadoInspeccion(fila["estado"]),
            descripcion=fila["descripcion"],
            fecha_hora=fila["fecha_hora"],
        )

    def __str__(self) -> str:
        return f"Inspeccion(equipo={self.equipo_id}, estado={self.estado.value})"