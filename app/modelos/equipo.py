# =============================================================
#  app/modelos/equipo.py — Modelo de datos: Equipo
# =============================================================
#
#  ¿Qué es un "modelo" en este contexto?
#  Es una clase Python que representa una entidad del negocio.
#  Tiene:
#    - Atributos (los datos que guarda)
#    - Validaciones (reglas que deben cumplirse)
#    - Método to_dict() para convertir a JSON fácilmente
#
#  IMPORTANTE: Este modelo NO habla con la base de datos.
#  Solo representa y valida datos.
#  El acceso a la BD estará en la capa "repositorio" (los DAO).
#
#  ¿Por qué separar modelo de repositorio?
#  Si un día cambiamos SQLite por PostgreSQL, los modelos
#  no cambian. Solo cambia cómo los guardamos.
# =============================================================

from dataclasses import dataclass, field
from typing import Optional

# dataclass es una forma moderna y limpia de crear clases
# que principalmente guardan datos.
# Con @dataclass no necesitamos escribir __init__ a mano:
# Python lo genera automáticamente a partir de los campos definidos.


@dataclass
class Equipo:
    """
    Representa un equipo físico de la central hidroeléctrica.

    Ejemplos: Turbina Francis N°1, Válvula compuerta 3, Generador principal.

    Attributes:
        id:        Identificador único en la BD (None si no está guardado aún).
        codigo:    Código interno único. Ej: "TRB-01", "VLV-03".
        nombre:    Nombre descriptivo. Ej: "Turbina Francis N°1".
        tipo:      Categoría del equipo. Ej: "turbina", "válvula".
        ubicacion: Lugar físico. Ej: "Sala de máquinas", "Compuerta 2".
        activo:    True si el equipo está en operación, False si fue dado de baja.
    """

    # Campos SIN valor por defecto → son obligatorios al crear el objeto
    codigo: str
    nombre: str

    # Campos CON valor por defecto → son opcionales
    tipo: Optional[str] = None
    ubicacion: Optional[str] = None
    activo: bool = True

    # id viene de la BD, por eso empieza en None.
    # Cuando guardamos el equipo, la BD le asigna un número.
    id: Optional[int] = None

    def validar(self) -> list[str]:
        """
        Verifica que los datos del equipo sean correctos.

        Returns:
            Lista de mensajes de error. Lista vacía = datos válidos.

        Uso:
            errores = equipo.validar()
            if errores:
                # mostrar errores al usuario
            else:
                # guardar en la BD
        """
        errores = []

        # strip() elimina espacios en blanco al inicio y al final.
        # Un campo que solo tiene espacios no es válido.
        if not self.codigo or not self.codigo.strip():
            errores.append("El código del equipo es obligatorio.")

        if not self.nombre or not self.nombre.strip():
            errores.append("El nombre del equipo es obligatorio.")

        # Longitud máxima para evitar datos absurdos
        if self.codigo and len(self.codigo) > 20:
            errores.append("El código no puede tener más de 20 caracteres.")

        if self.nombre and len(self.nombre) > 100:
            errores.append("El nombre no puede tener más de 100 caracteres.")

        return errores

    def to_dict(self) -> dict:
        """
        Convierte el objeto a un diccionario Python.

        Útil para:
        - Enviar datos como JSON a la vista (o a una API futura).
        - Serializar el objeto sin depender de la BD.

        Returns:
            dict con todos los campos del equipo.
        """
        return {
            "id":        self.id,
            "codigo":    self.codigo,
            "nombre":    self.nombre,
            "tipo":      self.tipo,
            "ubicacion": self.ubicacion,
            "activo":    self.activo,
        }

    @classmethod
    def desde_fila(cls, fila) -> "Equipo":
        """
        Crea un objeto Equipo a partir de una fila de SQLite.

        Args:
            fila: objeto sqlite3.Row con los campos de la tabla equipo.

        Returns:
            Instancia de Equipo con los datos de la fila.

        Este método de clase (@classmethod) actúa como constructor
        alternativo. Lo usan los DAO cuando cargan datos de la BD:
            equipo = Equipo.desde_fila(fila_de_sqlite)
        """
        return cls(
            id=fila["id"],
            codigo=fila["codigo"],
            nombre=fila["nombre"],
            tipo=fila["tipo"],
            ubicacion=fila["ubicacion"],
            activo=bool(fila["activo"]),
        )

    def __str__(self) -> str:
        """Representación legible del objeto (para print() y logs)."""
        return f"Equipo({self.codigo} - {self.nombre})"