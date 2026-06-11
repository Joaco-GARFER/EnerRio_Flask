from flask import Blueprint, render_template
from app.repositorio import equipo_dao, recorrida_dao, operador_dao

bp_principal = Blueprint("principal", __name__)


@bp_principal.route("/")
def index():
    equipos = equipo_dao.obtener_todos()
    operadores = operador_dao.obtener_todos()
    recorrida_activa = recorrida_dao.obtener_en_curso()
    recorridas_recientes = recorrida_dao.obtener_todas()[:5]

    return render_template(
        "index.html",
        total_equipos=len(equipos),
        total_operadores=len(operadores),
        recorrida_activa=recorrida_activa,
        recorridas_recientes=recorridas_recientes,
    )