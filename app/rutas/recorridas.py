from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from app.repositorio import recorrida_dao, equipo_dao, operador_dao
from app.modelos.recorrida import Recorrida
from app.modelos.inspeccion import Inspeccion, EstadoInspeccion

bp_recorridas = Blueprint("recorridas", __name__)


def _ahora() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@bp_recorridas.route("/")
def listar():
    recorridas = recorrida_dao.obtener_todas()
    return render_template("recorridas/lista.html", recorridas=recorridas)


@bp_recorridas.route("/iniciar", methods=["GET", "POST"])
def iniciar():
    activa = recorrida_dao.obtener_en_curso()
    if activa:
        flash("Ya hay una recorrida en curso. Finalizala antes de iniciar otra.", "warning")
        return redirect(url_for("recorridas.inspeccionar", recorrida_id=activa.id))

    if request.method == "POST":
        operador_id = request.form.get("operador_id", type=int)
        if not operador_id:
            flash("Debe seleccionar un operador.", "danger")
        else:
            recorrida = Recorrida(
                operador_id=operador_id,
                fecha_inicio=_ahora(),
            )
            recorrida_dao.guardar(recorrida)
            flash("Recorrida iniciada. Comenzá a registrar inspecciones.", "success")
            return redirect(url_for("recorridas.inspeccionar", recorrida_id=recorrida.id))

    operadores = operador_dao.obtener_todos()
    return render_template("recorridas/iniciar.html", operadores=operadores)


@bp_recorridas.route("/<int:recorrida_id>/inspeccionar", methods=["GET", "POST"])
def inspeccionar(recorrida_id: int):
    recorrida = recorrida_dao.obtener_por_id(recorrida_id)

    if not recorrida:
        flash("Recorrida no encontrada.", "danger")
        return redirect(url_for("recorridas.listar"))

    if not recorrida.esta_en_curso():
        flash("Esta recorrida ya fue finalizada.", "info")
        return redirect(url_for("recorridas.detalle", recorrida_id=recorrida_id))

    if request.method == "POST":
        equipo_id = request.form.get("equipo_id", type=int)
        estado_str = request.form.get("estado", "")
        descripcion = request.form.get("descripcion", "").strip() or None

        try:
            estado = EstadoInspeccion(estado_str)
        except ValueError:
            flash("Estado inválido.", "danger")
            estado = None

        if equipo_id and estado:
            inspeccion = Inspeccion(
                recorrida_id=recorrida_id,
                equipo_id=equipo_id,
                estado=estado,
                descripcion=descripcion,
                fecha_hora=_ahora(),
            )
            errores = inspeccion.validar()
            if errores:
                for e in errores:
                    flash(e, "danger")
            else:
                recorrida_dao.guardar_inspeccion(inspeccion)
                flash("Inspección registrada.", "success")

        return redirect(url_for("recorridas.inspeccionar", recorrida_id=recorrida_id))

    equipos = equipo_dao.obtener_todos()
    recorrida = recorrida_dao.obtener_por_id(recorrida_id)

    return render_template(
        "recorridas/inspeccionar.html",
        recorrida=recorrida,
        equipos=equipos,
        estados=EstadoInspeccion,
    )


@bp_recorridas.route("/<int:recorrida_id>/finalizar", methods=["POST"])
def finalizar(recorrida_id: int):
    recorrida = recorrida_dao.obtener_por_id(recorrida_id)

    if not recorrida or not recorrida.esta_en_curso():
        flash("No se puede finalizar esta recorrida.", "warning")
        return redirect(url_for("recorridas.listar"))

    observaciones = request.form.get("observaciones", "").strip() or None
    recorrida.finalizar(_ahora(), observaciones)
    recorrida_dao.actualizar(recorrida)

    flash("Recorrida finalizada correctamente.", "success")
    return redirect(url_for("recorridas.detalle", recorrida_id=recorrida_id))


@bp_recorridas.route("/<int:recorrida_id>")
def detalle(recorrida_id: int):
    recorrida = recorrida_dao.obtener_por_id(recorrida_id)

    if not recorrida:
        flash("Recorrida no encontrada.", "danger")
        return redirect(url_for("recorridas.listar"))

    return render_template("recorridas/detalle.html", recorrida=recorrida)