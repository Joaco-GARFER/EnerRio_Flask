# =============================================================
#  app/modelos/operador.py — Modelo de datos: Operador
# =============================================================

from dataclasses import dataclass
from typing import Optional


@dataclass
class Operador:
    """
    Representa al operador que realiza las recorridas.

    Attributes:
        nombre: Nombre completo del operador.
        legajo: Código único de identificación en la empresa.
        activo: True si el operador está habilitado para operar.
        id:     Identificador en la BD (None hasta que se guarda).
    """
    nombre: str
    legajo: str
    activo: bool = True
    id: Optional[int] = None

    def validar(self) -> list[str]:
        """Verifica que los datos del operador sean correctos."""
        errores = []

        if not self.nombre or not self.nombre.strip():
            errores.append("El nombre del operador es obligatorio.")

        if not self.legajo or not self.legajo.strip():
            errores.append("El legajo es obligatorio.")

        if self.legajo and len(self.legajo) > 20:
            errores.append("El legajo no puede tener más de 20 caracteres.")

        return errores

    def to_dict(self) -> dict:
        return {
            "id":     self.id,
            "nombre": self.nombre,
            "legajo": self.legajo,
            "activo": self.activo,
        }

    @classmethod
    def desde_fila(cls, fila) -> "Operador":
        return cls(
            id=fila["id"],
            nombre=fila["nombre"],
            legajo=fila["legajo"],
            activo=bool(fila["activo"]),
        )

    def __str__(self) -> str:
        return f"Operador({self.legajo} - {self.nombre})"